// Echo Vercel's IP location headers to the visitor's own browser. No logging, no storage.
module.exports = (req, res) => {
  const h = req.headers;
  const n = (v) => { const x = parseFloat(v); return Number.isFinite(x) ? x : null; };
  res.setHeader('Cache-Control', 'private, no-store');
  res.setHeader('X-Robots-Tag', 'noindex');
  res.status(200).json({
    lat: n(h['x-vercel-ip-latitude']),
    lng: n(h['x-vercel-ip-longitude']),
    region: h['x-vercel-ip-country-region'] || null,
    country: h['x-vercel-ip-country'] || null,
  });
};
