---
name: jwt-seguridad
description: "Implementa autenticación con JSON Web Token (JWT) con firma asimétrica, validación estricta de claims, rotación de claves y refresh tokens. Actívala al crear, validar o almacenar tokens JWT, al configurar middleware de autenticación o al auditar un flujo de tokens existente."
category: seguridad
tags: ["jwt", "autenticacion", "tokens", "criptografia", "api"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Seguridad con JWT

Directrices para usar JSON Web Tokens en autenticación y autorización.

## Cuándo usar

- Al emitir, validar o almacenar tokens JWT, o al configurar middleware de autenticación (Express, APIs, servicios internos).
- Al diseñar refresh tokens, revocación o rotación de claves, o al auditar un flujo de autenticación que ya usa JWT.

## Principios básicos

- Los JWT no son seguros por sí mismos: la seguridad depende de la implementación; valida siempre en el servidor, incluso entre servicios internos. Usa firma asimétrica (RS256, ES256) cuando sea posible, tokens de vida corta con refresco correcto y nunca guardes datos sensibles en el payload.

## Estructura del token

Un JWT es `header.payload.signature`. La cabecera incluye siempre `kid` para soportar rotación, `typ: "JWT"` explícito y nunca debe aceptar `alg: "none"`. Claims obligatorios: `iss` (emisor), `sub` (sujeto), `aud` (audiencia), `exp` (expiración), `iat` (emitido en). Recomendados: `nbf` (no válido antes de) y `jti` (identificador único para revocación).

```json
{ "alg": "RS256", "typ": "JWT", "kid": "key-identifier-for-rotation" }
{ "iss": "https://auth.example.com", "sub": "user-uuid-here", "aud": "https://api.example.com",
  "exp": 1704067200, "iat": 1704063600, "nbf": 1704063600, "jti": "unique-token-id" }
```

## Algoritmos de firma

- Asimétricos recomendados: `RS256` (RSA + SHA-256, el más soportado), `ES256` (ECDSA P-256, claves más pequeñas) y `EdDSA` (curva Edwards, el más seguro).
- Si necesitas simétrico, `HS256` solo con secreto fuerte de mínimo 256 bits (32 bytes): `crypto.randomBytes(64).toString('hex')`. Lista blanca: `const ALLOWED_ALGORITHMS = ['RS256', 'ES256', 'EdDSA'];`

## Creación de tokens

```javascript
function createToken(userId, roles) {
  const payload = { sub: userId, roles }; // claims personalizados al mínimo
  return jwt.sign(payload, fs.readFileSync('private.pem'), {
    algorithm: 'RS256', expiresIn: '15m', // tokens de acceso de vida corta
    issuer: 'https://auth.example.com', audience: 'https://api.example.com', keyid: 'current-key-id',
  });
}
// Vidas útiles: accessToken 15m (máximo) · refreshToken 7d con rotación · idToken 1h · passwordReset 15m · emailVerification 24h
```

## Validación de tokens

```javascript
const client = jwksClient({
  jwksUri: 'https://auth.example.com/.well-known/jwks.json',
  cache: true, cacheMaxAge: 600000, rateLimit: true, jwksRequestsPerMinute: 10,
});
async function validateToken(token) {
  const decoded = jwt.decode(token, { complete: true }); // decodifica sin verificar para obtener el kid
  if (!decoded) throw new Error('Invalid token format');
  if (!ALLOWED_ALGORITHMS.includes(decoded.header.alg)) throw new Error(`Algorithm ${decoded.header.alg} not allowed`);
  const key = await client.getSigningKey(decoded.header.kid);
  return jwt.verify(token, key.getPublicKey(), {
    algorithms: ALLOWED_ALGORITHMS, issuer: 'https://auth.example.com',
    audience: 'https://api.example.com', clockTolerance: 30, // 30 s por desfase de reloj
  });
}
function validateTokenClaims(decoded) { // checklist de claims
  const now = Math.floor(Date.now() / 1000);
  if (decoded.exp && decoded.exp < now) throw new Error('Token expired');
  if (decoded.nbf && decoded.nbf > now) throw new Error('Token not yet valid');
  if (decoded.iss !== EXPECTED_ISSUER) throw new Error('Invalid issuer');
  const aud = Array.isArray(decoded.aud) ? decoded.aud : [decoded.aud];
  if (!aud.includes(EXPECTED_AUDIENCE) || !decoded.sub) throw new Error('Invalid audience or subject');
  return true;
}
```

## Vulnerabilidades que hay que evitar

1. **Confusión de algoritmo**: `jwt.verify(token, secret)` acepta cualquier algoritmo; usa lista blanca: `{ algorithms: ['RS256'] }`.
2. **Algoritmo `none`**: recházalo siempre y comprueba `decoded.header.alg.toLowerCase() === 'none'` antes de verificar.
3. **Confusión de claves (RS256 vs HS256)**: con claves asimétricas nunca permitas algoritmos simétricos.
4. **Secretos HMAC débiles**: mínimo 256 bits (32 bytes) para HS256, 384 (48 bytes) para HS384 y 512 (64 bytes) para HS512.

```javascript
const ASYMMETRIC_ONLY = ['RS256','RS384','RS512','ES256','ES384','ES512','EdDSA'];
jwt.verify(token, publicKey, { algorithms: ASYMMETRIC_ONLY });
const genSecret = alg => crypto.randomBytes(Math.max(parseInt(alg.slice(2)) / 8, 32)).toString('hex');
```

## Almacenamiento y transmisión

- Mejor: cookie `HttpOnly` del backend (`httpOnly: true, secure: true, sameSite: 'strict', maxAge: 900000`); aceptable: en memoria (se pierde al refrescar).
- Evita `localStorage` (vulnerable a XSS) y `sessionStorage` para tokens sensibles; envía el token en `Authorization: Bearer <token>` y nunca en la URL (se registra, se cachea y queda en el historial).

## Refresh tokens, revocación y rotación de claves

- Almacena los refresh tokens de forma segura (cookie HttpOnly o servidor), rótalos en cada uso y, si puedes, lígalos al cliente.
- Mantén una lista de revocación por `jti` (usa Redis en producción) y compruébala tras verificar el token; en la rotación de claves, mantén varias claves y expón todas las públicas válidas en el JWKS.

```javascript
async function refreshAccessToken(refreshToken) {
  const decoded = await validateRefreshToken(refreshToken);
  if (await checkTokenRevocation(decoded.jti)) throw new Error('Refresh token has been revoked');
  const newAccessToken = createAccessToken(decoded.sub), newRefreshToken = createRefreshToken(decoded.sub);
  await revokeToken(decoded.jti); // rotación
  return { accessToken: newAccessToken, refreshToken: newRefreshToken };
}
const revokedTokens = new Set(); // en memoria; usa Redis en producción
const revokeToken = jti => revokedTokens.add(jti);
const isTokenRevoked = jti => revokedTokens.has(jti);
if (decoded.jti && isTokenRevoked(decoded.jti)) throw new Error('Token has been revoked');
const keyStore = { 'key-2024-01': {}, 'key-2023-12': {} }; // clave actual y anterior, aún válida
app.get('/.well-known/jwks.json', (req, res) => res.json({ keys: Object.entries(keyStore).map(([kid, key]) => ({
  kid, kty: 'RSA', use: 'sig', alg: 'RS256', n: key.publicKey.n, e: key.publicKey.e })) }));
```

## Middleware, pruebas y antipatrones

```javascript
app.get('/api/protected', expressJwt({
  secret: jwksRsa.expressJwtSecret({ cache: true, rateLimit: true, jwksRequestsPerMinute: 5,
    jwksUri: 'https://auth.example.com/.well-known/jwks.json' }),
  audience: 'https://api.example.com', issuer: 'https://auth.example.com', algorithms: ['RS256'],
}), (req, res) => res.json({ user: req.auth.sub })); // req.auth contiene el token decodificado

await expect(validateToken(createToken({ exp: Math.floor(Date.now()/1000) - 3600 }))).rejects.toThrow('expired'); await expect(validateToken(createToken({ iss: 'https://evil.com' }))).rejects.toThrow('issuer');
await expect(validateToken('eyJhbGciOiJub25lIiwidHlwIjoiSldUIn0.eyJzdWIiOiIxMjM0NTY3ODkwIn0.')).rejects.toThrow('algorithm');
```

Antipatrones que evitar: usar JWT para gestionar sesiones en aplicaciones web; guardar datos sensibles en el payload (solo está codificado, no cifrado); no validar todos los claims; usar secretos débiles o embebidos; no implementar expiración; confiar en la cabecera `alg` sin validarla; no rotar los refresh tokens; registrar tokens completos en los logs.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/jwt-security/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción y condensación al español: Program13CU.
