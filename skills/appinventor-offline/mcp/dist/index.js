#!/usr/bin/env node
/**
 * Punto de entrada del servidor MCP `appinventor-offline`.
 *
 * Transporte: stdio. stdout es el canal del protocolo JSON-RPC, así que **todo**
 * diagnóstico va a stderr.
 */
import { serveStdio } from '@modelcontextprotocol/server/stdio';
import { ToolError, loadConfig } from './config.js';
import { createServer } from './server.js';
function main() {
    let config;
    try {
        config = loadConfig();
    }
    catch (error) {
        if (error instanceof ToolError) {
            console.error(`[appinventor-offline-mcp] ${error.message}`);
            if (error.hint)
                console.error(`[appinventor-offline-mcp] ${error.hint}`);
        }
        else {
            console.error('[appinventor-offline-mcp] Error de configuración:', error);
        }
        process.exitCode = 1;
        return;
    }
    console.error(`[appinventor-offline-mcp] proyectos: ${config.projectsDir} · escritura: ${config.allowWrite ? 'activada' : 'desactivada'}`);
    void serveStdio(() => createServer(config));
}
main();
