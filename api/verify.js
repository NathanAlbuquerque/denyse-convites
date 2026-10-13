export default function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'POST, OPTIONS');
  res.setHeader('Access-Control-Allow-Headers', 'Content-Type');

  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  if (req.method !== 'POST') {
    return res.status(405).json({ success: false, error: 'Método não permitido' });
  }

  try {
    const { code, token } = req.body || {};
    const validCode = process.env.PORTAL_PASSWORD || process.env.PORTAL_CODE || '926535';

    // Se já tiver token salvo no sessionStorage/localStorage, valida integridade
    if (token) {
      try {
        const decoded = Buffer.from(token, 'base64').toString('utf8');
        if (decoded.startsWith('portal_') && decoded.endsWith(`_${validCode}`)) {
          return res.status(200).json({ success: true, valid: true });
        }
      } catch (e) {}
    }

    // Valida o PIN numérico de 6 dígitos
    const cleanInput = String(code || '').trim().replace(/\D/g, '');
    const cleanValid = String(validCode).trim().replace(/\D/g, '');

    if (cleanInput.length === 6 && cleanInput === cleanValid) {
      const authToken = Buffer.from(`portal_${Date.now()}_${validCode}`).toString('base64');
      return res.status(200).json({ success: true, token: authToken });
    }

    return res.status(401).json({ success: false, error: 'Código de acesso incorreto.' });
  } catch (err) {
    return res.status(500).json({ success: false, error: 'Erro ao validar código.' });
  }
}
