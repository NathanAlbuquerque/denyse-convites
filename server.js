import http from 'http';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const PORT = process.env.PORT || 3000;
const VALID_PIN = process.env.PORTAL_PASSWORD || '926535';

const MIME_TYPES = {
    '.html': 'text/html; charset=utf-8',
    '.css': 'text/css; charset=utf-8',
    '.js': 'text/javascript; charset=utf-8',
    '.json': 'application/json; charset=utf-8',
    '.png': 'image/png',
    '.jpg': 'image/jpeg',
    '.jpeg': 'image/jpeg',
    '.webp': 'image/webp',
    '.svg': 'image/svg+xml',
    '.mp3': 'audio/mpeg',
    '.mp4': 'video/mp4',
    '.otf': 'font/otf',
    '.ttf': 'font/ttf',
    '.woff': 'font/woff',
    '.woff2': 'font/woff2',
    '.ico': 'image/x-icon'
};

const server = http.createServer((req, res) => {
    // CORS headers
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET, POST, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

    if (req.method === 'OPTIONS') {
        res.writeHead(200);
        res.end();
        return;
    }

    const parsedUrl = new URL(req.url, `http://${req.headers.host || 'localhost'}`);
    let pathname = decodeURIComponent(parsedUrl.pathname);

    // Endpoint de autenticação PIN
    if (pathname === '/api/verify' && req.method === 'POST') {
        let body = '';
        req.on('data', chunk => { body += chunk; });
        req.on('end', () => {
            try {
                const data = JSON.parse(body || '{}');
                const code = String(data.code || '').trim().replace(/\D/g, '');
                if (code === VALID_PIN) {
                    const token = Buffer.from(`portal_${Date.now()}_${VALID_PIN}`).toString('base64');
                    res.writeHead(200, { 'Content-Type': 'application/json' });
                    res.end(JSON.stringify({ success: true, token }));
                } else {
                    res.writeHead(401, { 'Content-Type': 'application/json' });
                    res.end(JSON.stringify({ success: false, error: 'Código de acesso incorreto.' }));
                }
            } catch (err) {
                res.writeHead(400, { 'Content-Type': 'application/json' });
                res.end(JSON.stringify({ success: false, error: 'Requisição inválida.' }));
            }
        });
        return;
    }

    // Mapeamento de rotas e aliases amigáveis (com e sem prefixo dr/dra)
    const CLIENT_MAP = {
        'rodrigo-almeida': 'rodrigo-almeida',
        'dr-rodrigo-almeida': 'rodrigo-almeida',
        'allana-maceno': 'allana-maceno',
        'dra-allana-maceno': 'allana-maceno',
        'amanda-sousa': 'amanda-sousa',
        'dra-amanda-sousa': 'amanda-sousa',
        'emilly-victoria': 'emilly-victoria',
        'dra-emilly-victoria': 'emilly-victoria',
        'mylena-gomes': 'mylena-gomes',
        'dra-mylena-gomes': 'mylena-gomes',
        'naiely-costa': 'naiely-costa',
        'dra-naiely-costa': 'naiely-costa',
        'kelly-noleto': 'kelly-noleto',
        'dra-kelly-noleto': 'kelly-noleto',
        'matheus-matos': 'matheus-matos',
        'dr-matheus-matos': 'matheus-matos'
    };

    // Rotas amigáveis (Clean URLs estilo Vercel)
    if (pathname === '/' || pathname === '') {
        pathname = '/index.html';
    } else {
        const segments = pathname.replace(/^\//, '').split('/');
        const firstSegment = segments[0];
        if (CLIENT_MAP[firstSegment]) {
            const targetFolder = CLIENT_MAP[firstSegment];
            const rest = segments.slice(1).join('/');
            if (!rest || rest === 'index.html') {
                pathname = `/clientes/${targetFolder}/index.html`;
            } else {
                pathname = `/clientes/${targetFolder}/${rest}`;
            }
        }
    }

    // Prevenção de Path Traversal
    const safePath = path.normalize(pathname).replace(/^(\.\.[/\\])+/, '');
    let filePath = path.join(__dirname, safePath);

    // Se for pasta, tenta index.html
    try {
        if (fs.existsSync(filePath) && fs.statSync(filePath).isDirectory()) {
            filePath = path.join(filePath, 'index.html');
        }
    } catch (_) {}

    // Verifica se arquivo existe
    fs.stat(filePath, (err, stats) => {
        if (err || !stats.isFile()) {
            res.writeHead(404, { 'Content-Type': 'text/html; charset=utf-8' });
            res.end(`<!DOCTYPE html><html><body style="font-family:sans-serif;padding:40px;background:#0f0f11;color:#fff;"><h1>404 - Arquivo não encontrado</h1><p><a href="/" style="color:#d4af37">Voltar para a Central</a></p></body></html>`);
            return;
        }

        const ext = path.extname(filePath).toLowerCase();
        const contentType = MIME_TYPES[ext] || 'application/octet-stream';

        // Suporte a HTTP Range para reprodução suave de áudio MP3
        if (ext === '.mp3' && req.headers.range) {
            const range = req.headers.range;
            const parts = range.replace(/bytes=/, '').split('-');
            const start = parseInt(parts[0], 10);
            const end = parts[1] ? parseInt(parts[1], 10) : stats.size - 1;
            const chunksize = (end - start) + 1;
            const file = fs.createReadStream(filePath, { start, end });

            res.writeHead(206, {
                'Content-Range': `bytes ${start}-${end}/${stats.size}`,
                'Accept-Ranges': 'bytes',
                'Content-Length': chunksize,
                'Content-Type': contentType
            });
            file.pipe(res);
            return;
        }

        res.writeHead(200, {
            'Content-Type': contentType,
            'Content-Length': stats.size,
            'Accept-Ranges': 'bytes',
            'Cache-Control': ext === '.html' ? 'no-cache' : 'public, max-age=31536000'
        });

        fs.createReadStream(filePath).pipe(res);
    });
});

server.listen(PORT, () => {
    console.log(`\n\x1b[33m✦ Denyse Convites — Servidor de Desenvolvimento Local Ativo\x1b[0m`);
    console.log(`\x1b[90m-------------------------------------------------------------\x1b[0m`);
    console.log(`  \x1b[32m➜\x1b[0m Central de Projetos:   \x1b[36mhttp://localhost:${PORT}/\x1b[0m`);
    console.log(`  \x1b[32m➜\x1b[0m Matheus Matos:         \x1b[36mhttp://localhost:${PORT}/matheus-matos\x1b[0m`);
    console.log(`  \x1b[32m➜\x1b[0m Kelly Nolêto:          \x1b[36mhttp://localhost:${PORT}/kelly-noleto\x1b[0m`);
    console.log(`  \x1b[32m➜\x1b[0m Naiely Costa:          \x1b[36mhttp://localhost:${PORT}/naiely-costa\x1b[0m`);
    console.log(`  \x1b[32m➜\x1b[0m Rodrigo Almeida:       \x1b[36mhttp://localhost:${PORT}/rodrigo-almeida\x1b[0m`);
    console.log(`  \x1b[32m➜\x1b[0m Allana Maceno:         \x1b[36mhttp://localhost:${PORT}/allana-maceno\x1b[0m`);
    console.log(`  \x1b[32m➜\x1b[0m Amanda Sousa:          \x1b[36mhttp://localhost:${PORT}/amanda-sousa\x1b[0m`);
    console.log(`  \x1b[32m➜\x1b[0m Mylena Gomes:          \x1b[36mhttp://localhost:${PORT}/mylena-gomes\x1b[0m`);
    console.log(`  \x1b[32m➜\x1b[0m Emilly Victoria:       \x1b[36mhttp://localhost:${PORT}/emilly-victoria\x1b[0m`);
    console.log(`  \x1b[33m🔑\x1b[0m Senha / PIN de Acesso: \x1b[1m\x1b[33m926535\x1b[0m`);
    console.log(`\x1b[90m-------------------------------------------------------------\x1b[0m\n`);
});
