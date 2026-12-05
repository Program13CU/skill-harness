---
name: oauth-implementacion
description: "Implementa flujos OAuth 2.0 y OAuth 2.1 con PKCE: validación de state, rotación de tokens, validación de redirect URI y gestión de scopes. Actívala al integrar login con proveedores externos, al montar un servidor de autorización o al revisar un flujo OAuth existente."
category: seguridad
tags: ["oauth", "pkce", "autenticacion", "tokens", "api"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Implementación de OAuth

Directrices para implementar flujos de autenticación OAuth 2.0 y 2.1.

## Cuándo usar

- Al integrar "Iniciar sesión con…" de un proveedor externo (Google, GitHub, Auth0…) o al montar un servidor de autorización propio.
- Al revisar, endurecer o depurar un flujo OAuth (callback, `state` o intercambio de tokens).

## Principios básicos y requisitos de OAuth 2.1

- Usa siempre patrones de OAuth 2.1 (PKCE obligatorio, sin flujo implícito) y HTTPS en todas las comunicaciones.
- Implementa una gestión correcta de `state` para protección CSRF, mínimo privilegio en los scopes y validación de todos los tokens en el servidor.
- PKCE es obligatorio para TODOS los clientes del flujo de código de autorización; el grant implícito (implicit) y el de credenciales de propietario de recursos (password) se eliminan.
- Los redirect URI deben compararse por coincidencia exacta de cadena y los refresh tokens deben estar restringidos al emisor (sender-constrained) o usar rotación.

## Flujo de código de autorización con PKCE

```javascript
// 1. Parámetros PKCE
const genVerifier = () => base64URLEncode(crypto.getRandomValues(new Uint8Array(32)));
async function genChallenge(verifier) {
  const digest = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(verifier));
  return base64URLEncode(new Uint8Array(digest));
}
const base64URLEncode = b => btoa(String.fromCharCode(...b)).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');

// 2. Petición de autorización
async function initiateOAuthFlow() {
  const codeVerifier = genVerifier(), codeChallenge = await genChallenge(codeVerifier);
  const state = generateSecureRandomString();
  sessionStorage.setItem('oauth_code_verifier', codeVerifier); // guarda para verificar después
  sessionStorage.setItem('oauth_state', state);
  const params = new URLSearchParams({
    response_type: 'code', client_id: CLIENT_ID, redirect_uri: REDIRECT_URI,
    scope: 'openid profile email', state, code_challenge: codeChallenge, code_challenge_method: 'S256',
  });
  window.location.href = `${AUTHORIZATION_ENDPOINT}?${params}`;
}

// 3. Callback e intercambio de tokens
async function handleCallback() {
  const params = new URLSearchParams(window.location.search);
  const code = params.get('code'), state = params.get('state'), error = params.get('error');
  if (error) throw new Error(`OAuth error: ${error} - ${params.get('error_description')}`);
  if (state !== sessionStorage.getItem('oauth_state')) {
    throw new Error('Invalid state parameter - possible CSRF attack'); // previene CSRF
  }
  const response = await fetch(TOKEN_ENDPOINT, {
    method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ grant_type: 'authorization_code', code, redirect_uri: REDIRECT_URI,
      client_id: CLIENT_ID, code_verifier: sessionStorage.getItem('oauth_code_verifier') }),
  });
  if (!response.ok) throw new Error('Token exchange failed');
  sessionStorage.removeItem('oauth_code_verifier'); sessionStorage.removeItem('oauth_state');
  return await response.json();
}
```

## Implementación en el servidor

```javascript
// Intercambio de tokens para cliente confidencial
app.post('/oauth/callback', async (req, res) => {
  const { code, state } = req.body;
  if (state !== req.session.oauthState) return res.status(400).json({ error: 'Invalid state' });
  try {
    const tokenResponse = await fetch(TOKEN_ENDPOINT, {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded',
        // Autenticación del cliente confidencial
        Authorization: `Basic ${Buffer.from(`${CLIENT_ID}:${CLIENT_SECRET}`).toString('base64')}` },
      body: new URLSearchParams({ grant_type: 'authorization_code', code, redirect_uri: REDIRECT_URI,
        code_verifier: req.session.codeVerifier }),
    });
    const tokens = await tokenResponse.json();
    req.session.accessToken = tokens.access_token; // guarda los tokens en el servidor
    req.session.refreshToken = tokens.refresh_token;
    res.redirect('/dashboard');
  } catch (error) { res.status(500).json({ error: 'Token exchange failed' }); }
});

// Validación del token de acceso contra el JWKS del emisor
const client = jwksClient({ jwksUri: `${ISSUER}/.well-known/jwks.json`, cache: true, cacheMaxAge: 600000 });
const getSigningKey = (header, cb) => client.getSigningKey(header.kid,
  (err, key) => err ? cb(err) : cb(null, key.getPublicKey()));
const validateToken = token => new Promise((resolve, reject) => jwt.verify(token, getSigningKey, {
  audience: EXPECTED_AUDIENCE, issuer: EXPECTED_ISSUER, algorithms: ['RS256'], // lista blanca
}, (err, decoded) => err ? reject(err) : resolve(decoded)));

// Rotación del refresh token
async function refreshAccessToken(refreshToken) {
  const response = await fetch(TOKEN_ENDPOINT, {
    method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({ grant_type: 'refresh_token', refresh_token: refreshToken, client_id: CLIENT_ID }),
  });
  if (!response.ok) throw new Error('Refresh token invalid'); // expirado o revocado
  return await response.json();
  // Con rotación activa recibes un refresh token nuevo: guarda el nuevo e invalida el anterior.
}
```

## Requisitos de seguridad

- Redirect URI: coincidencia exacta de cadena, sin comodines — `const ALLOWED_REDIRECT_URIS = ['https://myapp.com/callback', 'https://myapp.com/oauth/callback']; const validateRedirectUri = uri => ALLOWED_REDIRECT_URIS.includes(uri);` — y scopes: solicita el mínimo necesario y valídalos en el servidor con `SCOPES = { basic: 'openid profile email', readOnly: 'openid profile email read:data', fullAccess: 'openid profile email read:data write:data' }` y `validateScopes`, que comprueba que cada scope pedido está en la lista permitida.

## Vulnerabilidades comunes que hay que prevenir

1. **Inyección del código de autorización**: usa siempre PKCE; el `code_verifier` garantiza que solo el solicitante original puede canjear el código.
2. **Ataques CSRF**: genera y valida siempre `state` (`crypto.randomBytes(32).toString('hex')`), guárdalo en sesión y compruébalo en el callback.
3. **Open redirect**: nunca construyas el redirect URI desde input del usuario (`req.query.redirect_uri`); usa URIs de la lista blanca.
4. **Fuga de tokens**: nunca registres tokens en logs (`console.log('User authenticated')` sí, `console.log(\`Token: ${accessToken}\`)` NUNCA) ni los incluyas en URLs; usa la cabecera `Authorization: Bearer <token>`.

## Almacenamiento de tokens y errores

- Navegador: en memoria (lo más seguro, se pierde al refrescar), cookies `HttpOnly` (`Secure`, `HttpOnly`, `SameSite=Strict`) o `sessionStorage` (se borra al cerrar la pestaña); evita `localStorage` (vulnerable a XSS). Servidor: guarda los tokens cifrados en sesión o base de datos (`encrypt(accessToken, SESSION_ENCRYPTION_KEY)`).
- Errores OAuth estándar a mapear con mensajes amigables: `invalid_request` (falta un parámetro), `unauthorized_client` (cliente no autorizado), `access_denied` (el usuario denegó), `unsupported_response_type`, `invalid_scope`, `server_error` y `temporarily_unavailable`. Registra el error y su descripción sin exponer detalles internos.

## Checklist de pruebas

- [ ] El flujo PKCE funciona correctamente y se valida el parámetro `state`, rechazando uno inválido.
- [ ] Se gestiona la expiración de tokens y la rotación del refresh token.
- [ ] Se rechazan los tokens inválidos y se validan los redirect URI.
- [ ] Los scopes se aplican correctamente y los errores se gestionan con elegancia.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/oauth-implementation/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción y condensación al español: Program13CU.
