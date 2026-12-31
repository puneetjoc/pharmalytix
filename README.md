# Pharmalytix

Quantitative Analytical & Formulation Workbench for Pharmaceutical Research (`https://pharmalytix.pages.dev`).

## Repository Structure

```text
pharmalytix/
├── index.html                        # Self-contained frontend (14 tools, 4 Free + 10 Pro ₹9)
├── functions/
│   └── api/
│       ├── cashfree-order.js         # Cloudflare Pages Function: creates ₹9 Cashfree order
│       └── cashfree-verify.js        # Cloudflare Pages Function: verifies PAID order status
└── README.md
```

## Deploy to GitHub + Cloudflare Pages

1. **Upload all files** (`index.html`, `functions/`, and `README.md`) to the root of your GitHub repository (`puneetjoc/pharmalytix`).
2. In **Cashfree Merchant Dashboard → Developers → API Keys**, copy your **App ID** and **Secret Key** (use Sandbox keys first for testing, then Production keys when going live).
3. In **Cloudflare Dashboard → Workers & Pages → `pharmalytix` → Settings → Variables and Secrets**, add:
   - `CASHFREE_APP_ID` = your Cashfree App ID
   - `CASHFREE_SECRET_KEY` = your Cashfree Secret Key *(mark as Encrypted / Secret)*
   - `CASHFREE_ENV` = `sandbox` (for testing) or `production` (for live ₹9 payments)
4. Save the variables and trigger a redeploy (or push any commit).
5. *(Optional)* In Cashfree Dashboard → Developers → Whitelisting, add `https://pharmalytix.pages.dev` if domain whitelisting is enabled on your account.

## Testing Tips

- On the live domain, the **Test ₹9 Unlock** preview button is automatically hidden. Add `?preview=1` to your URL if you want to test the unlock UI without paying.
- Built-in academic access codes (`puneetjoc`, `rkk`) unlock the selected Pro tool for a single use for faculty/reviewers.
