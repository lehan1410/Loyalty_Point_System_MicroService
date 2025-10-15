
# Loyalty Point System — Full Static Render-Ready

Includes gateway + 7 microservices + shared + frontend (static CSS/JS).

## Auto API
Frontend JS computes API base dynamically:
```
const API_BASE = window.location.origin + "/api";
```
Gateway proxies `/api/<service>/...` to real services set by environment variables.

## Deploy (Render)
- Create 8 Web Services: gateway + 7 services
- On gateway set env vars:
  GATEWAY_DOMAIN=https://loyalty-point-system.onrender.com
  USER_SERVICE_URL=...
  NOTIFICATION_SERVICE_URL=...
  BRAND_SERVICE_URL=...
  CAMPAIGN_SERVICE_URL=...
  POINT_SERVICE_URL=...
  VOUCHER_SERVICE_URL=...
  AD_SERVICE_URL=...
- Verify `/health` on each service.
