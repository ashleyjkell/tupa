# Tupa Healthcare training pack

Tupa Healthcare is a UK health insurance and healthcare group with no shareholders: profits are reinvested in care. Tupa Insurance covers about 520,000 people through corporate schemes, SME and individual policies, and the group runs 44 dental centres, 14 care homes, 11 health clinics and a diagnostic centre.

Tupa Healthcare is **fictional**: a practice environment for Microsoft 365 Copilot training. Every person,
client, supplier and figure is invented.

**Live site:** https://ashleyjkell.github.io/tupa/ (dashboard plus a download of the full pack).

## How it's built
`spec/` holds the JSON world model, datasets and content. The builder in `tools/fictional-company` renders it into
the pack, and a GitHub Actions workflow rebuilds and publishes the site on every push.

```
pip install -r tools/fictional-company/requirements.txt
python tools/fictional-company/scripts/build_pack.py .
```

To load it into a Microsoft 365 tenant, see `M365 Provisioning/README.md` inside the pack.
