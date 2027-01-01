---
type: mesh
title: The mesh
updated: 2026-12-30
authority: omarchy
tags: [hermes, tailscale, mesh, devices]
---

# The mesh

One authority, every device attached. This file is the record of what is actually
wired, verified, and how to re-verify it.

## Authority

| Field | Value |
|---|---|
| Authority host | `omarchy` (100.68.42.68), tailnet `tail6ff78b.ts.net` |
| Web app (dashboard) | **https://omarchy.tail6ff78b.ts.net/** — tailscale serve 443 → 127.0.0.1:9119 |
| Gateway API | https://omarchy.tail6ff78b.ts.net:9443/ → 127.0.0.1:8091 |
| TurboFit gateway | `omarchy` 0.0.0.0:8091, tailnet-exposed via serve 9443; peers federated (see below) |
| Auth | Nous OAuth (`/auth/login?provider=nous`), flows `cookie` + `native_pkce`. `basic` was the recorded fallback (`auth_providers: ["basic","nous"]`) but since the 0.23.6 upgrade `/api/status` reports `auth_providers: ["nous"]` only and `/login` shows just the Nous button — `HERMES_DASHBOARD_BASIC_AUTH_SECRET` is still set in `.env`, so the fallback exists but is not offered. Observed 2026-12-02. On **1.0.5 (2026-12-17)** `/api/status` reports `auth_providers: ["basic","nous"]` again — both are offered |
| Verified | 2026-12-02 — `/api/status` → version 0.23.6, gateway_running true, overall ok; OAuth authorize redirect carries `redirect_uri=https://omarchy.tail6ff78b.ts.net/auth/callback` (tailnet origin, unlike the vps); `:8091/v1/models` 200; disk 55% used / 7.5 TB free. Serve config read **2026-12-03**: 443 → 9119 **plus path proxies** — `/pet` → 8788, `/pwa` → 9131, `/llm/` → 8100, `/vault` → 8099, `/sw.js` + `/manifest.webmanifest` → 9131 — with 9443 → 8091 and 9444 → 9127 unchanged. 8788 is the **pet-service** backend, not a TurboFit port, which explains the 23-day `443 → 8788` reading on the vps as a pet proxy rather than a mis-pointed gateway. Re-verified **2026-12-04**: authority `/api/status` 0.23.6, gateway/dashboard/platforms ok, overall ok, `:9443/v1/models` 200, disk 55% used / 7.4 TB free, uptime 20 d; vps (retired) serve unchanged — 8443 → 9119, 443 → 8788 with no pet backend on that box, so its root returns 502 while its own `:8091` is a live TurboFit gateway (`/v1/models` 200). Re-verified **2026-12-10**: authority `/api/status` **1.0.0** (release 2026.9.24) — gateway/dashboard/platforms all `ok`, overall `ok`, `:8091/v1/models` 200, disk 51% used / 8.2 TB free; vps serve unchanged (8443 → 9119, 443 → 8788, root 502), ts.net cert valid to **2027-02-01** (Let's Encrypt). Re-verified **2026-12-17**: authority `/api/status` **1.0.5**, gateway ok, dashboard **degraded** (1 unhandled error at 08:28:01, selftest unknown), storage/platforms ok, `auth_providers` back to `["basic","nous"]` (was `["nous"]`-only from 0.23.6 through 1.0.4); serve 443 path proxy `/llm/` now → 8095 (recorded 8100 on 12-03), 9443 → 8091 unchanged but **502** because the TurboFit stack is stopped; vps serve unchanged (8443 → 9119, 443 → 8788, root 502). Re-verified **2026-12-23**: `/api/status` **1.0.8**, gateway running/ok, **dashboard `degraded`** — `recent_unhandled_errors` 30 → 60 within ~40 s (windowed counter), `last_error_at` moving, `selftest: unknown`, `overall: degraded`; responses are intermittent (6 SOCKS samples: five 200 at 0.5–5 s, one 000 at the 12 s timeout) and the desk app logs `Timed out connecting to Hermes backend after 30000ms` on `GET /api/status`; cause looks like CPU starvation — the gateway process (pid 843148, `gateway run`, also the :9119 listener) has sat at ~100 % CPU for its 3 h 22 m lifetime, load avg 5.2, with four `omarchy-agent-usage-{claude,agy}` scanners at ~107 % each, and 194 `run_profile_reconcile` entries since 12-22 22:15 (one `klerik` adapter-start failure at 22:30:49 inside `discover_plugins`). Root/login still `302` → `/auth/login?provider=nous`, `auth_providers ["basic","nous"]`, `:9443/v1/models` 200. Re-verified **2026-12-24**: `overall: ok` — the 12-23 degradation cleared on its own: dashboard `ok`, `recent_unhandled_errors` **0**, `selftest: unknown`, gateway `running`, storage/platforms `ok`; root `302` in 0.18 s, `/auth/login?provider=nous` `302` in 0.20 s, `:9443/v1/models` `200` in 0.18 s; load avg **0.74** (was 5.2) and no process above ~22 % CPU (was four usage scanners at ~107 %); **TurboFit stack back up** — `turbofit-gateway` + `hermes-gateway` active as *user* units (`systemctl --user`), `127.0.0.1:9119` (hermes pid 1911), `0.0.0.0:8091` (python pid 1641), `127.0.0.1:8095` (llama-server pid 1638), `:8091/v1/models` lists `qwen4-35b-a3b` local + `auto` (no remote peer model); disk 55 % used / 7.5 TB free, uptime 15 h 49 m. |

**vps checks 2026-12-26 (23:25 UTC):** vps dashboard **1.1.1** — `overall: ok`, dashboard ok (`recent_unhandled_errors` 0), platforms 2/2 connected, `gateway_state: draining` and `auth_providers: ["drain-secret","nous"]` unchanged; OAuth still the login flow offered (`302` → `/auth/login?provider=nous&next=%2F` through SOCKS on `:8443`). Container cycled ~23:02 (uptime 23 min); tailscaled came back on its own at 23:03:44 (pid 1042, SOCKS 1055) — no restart by the run. Serve unchanged: 8443 → 127.0.0.1:9119, 443 → 127.0.0.1:8788 (root 502, the documented pet-proxy gap). Control-plane map staleness back: `Health` "hasn't received a network map from the coordination server in 2m9s", self listed offline, data path fine (SOCKS 302, omarchy reachable). Authority omarchy: root `302` → `/login?next=%2F`, `/api/status` 1.0.8 `overall: ok` (0 unhandled errors), `auth_providers ["nous","basic"]`, `:9443/v1/models` 200. Devices: omarchy active, pixel-fold-1 / surface-duo-2 / chriss-s10 online, MacBook offline since 12-25 (laptop), pixel-fold offline 12 d.

**vps checks 2026-12-28 (23:38 UTC):** vps dashboard **1.1.1** — `overall: ok`, dashboard ok (0 unhandled errors), platforms 2/2 connected, `gateway_state: draining`, `auth_providers: ["drain-secret","nous"]`; OAuth still offered (`302` → `/auth/login?provider=nous&next=%2F` via SOCKS on `:8443`). Container suspended ~24 h and resumed 23:26:48 (uptime 49 min at check; tailscaled pid 1042 started 22:49:48 by itself — no restart by the run). Serve unchanged: 8443 → 127.0.0.1:9119, 443 → 127.0.0.1:8788 (root 502, the documented pet-proxy gap). Control plane still not syncing: netmap poll timing out every 2 min since the 23:26 wake (`not-in-map-poll` warnable at 23:35:48), last successful netmap **2026-12-26 23:30**, self listed offline — data path fine (SOCKS 302; omarchy dashboard 302, `omarchy:8091/v1/models` 200). Roster now lists MacBook as online for the first time since 12-25, but its gateway `100.81.37.77:8091` still refuses (`000`) and the map is stale, so treat the flag as unconfirmed; pixel-fold offline 14 d; omarchy / pixel-fold-1 / surface-duo-2 / chriss-s10 online. Disk 43 % used / 54 G free.

**vps checks 2026-12-29 (10:17 UTC):** vps dashboard 302 → `/auth/login?provider=nous` (OAuth offered); container up 1h01 after the 12-28 cycle, disk 43 % used / 54 G free; tailscaled running (pid 1042, SOCKS 1055) and the control plane is **synced again** — `Health` empty, self `Online: true`, last stale-netmap entry cleared. Serve unchanged: 8443 → 127.0.0.1:9119, 443 → 127.0.0.1:8788 (root 502, the documented pet-proxy gap — not 8091 as the loop checklist expects). SOCKS 302 on `:8443` ✓; omarchy root 302 and `omarchy:8091/v1/models` 200. Roster: omarchy, christophers-macbook-pro, chriss-s10, pixel-fold-1 online; **surface-duo-2 offline since 12-28** (listed online yesterday; phone-side absence, not treated as failure); pixel-fold offline 15 d. MacBook flag online but `100.81.37.77:8091/v1/models` still refuses (`000`), so federation still off.

**vps checks 2026-12-30 (15:11 UTC):** vps dashboard **1.1.2** (was 1.1.1 on 12-28/12-29 — platform auto-update), `overall: ok`, dashboard ok (0 unhandled errors), platforms 2/2 connected, `gateway_state: draining` and `auth_providers: ["drain-secret","nous"]` unchanged, `bound_host 0.0.0.0` (platform-managed). Container cycled 14:35 and userspace tailscaled was already up (pid 1009, started 14:37:59, SOCKS 1055) — no restart by the run. Serve unchanged: 8443 → 127.0.0.1:9119, 443 → 127.0.0.1:8788 (root 502, the documented pet-proxy gap). Control plane stale again since the 14:36 boot: `Health` "hasn't received a network map… in 2m9s" + "Unable to connect to the Tailscale coordination server…", `PollNetMap: context canceled` every 2 min 15:01:59–15:10:00, self listed offline — data path fine (SOCKS 302 on `:8443`; omarchy 302, `omarchy:8091/v1/models` 200). Authority omarchy healthy: root `302` → `/login?next=%2F`, `/api/status` 1.0.8 `overall: ok` (0 unhandled errors), `auth_providers ["nous","basic"]`, `:9443/v1/models` 200, direct `100.68.42.68:8091/v1/models` 200 (`auto`, `qwen4-35b-a3b`). Roster: omarchy, christophers-macbook-pro, chriss-s10 online; **pixel-fold-1 offline 13 h** (online 12-29; phone-side); surface-duo-2 offline 2 d (last seen 12-27 19:12); pixel-fold offline 16 d (12-14). MacBook's gateway `100.81.37.77:8091` still refuses (`000`). Disk 43 % used / 54 G free.

**vps checks 2026-12-31 (20:07 UTC):** vps dashboard **1.1.2** (`overall: ok`, gateway ok, dashboard ok with 0 unhandled errors, platforms 2/2 connected, `gateway_state: draining` and `auth_providers: ["drain-secret","nous"]` unchanged, `bound_host 0.0.0.0` platform-managed); container cycled 18:44 and userspace tailscaled came back on its own at 18:47:13 (pid 1009, SOCKS 1055) — no restart by the run. The daemon then logged `time jump detected (slept 20h43m26s), probably wake from sleep` at 20:06:46 (27 s before this check), so the container was suspended, not up 1 h 23 m as `uptime` suggests. Serve unchanged: 8443 → 127.0.0.1:9119, 443 → 127.0.0.1:8788 (root `502` through SOCKS, the documented pet-proxy gap). OAuth offered: SOCKS `302` → `/auth/login?provider=nous&next=%2F` (`server: uvicorn`); loopback `:8091/v1/models` 200. Disk 43 % used / 54 G free (57 % headroom). **Recurring, day 2 of this episode:** control-plane map stale — `Health` "Unable to connect to the Tailscale coordination server…", `Self.Online: false`, `PollNetMap: context canceled` after the 20:06:46 rebind; data path fine both ways (SOCKS 302 on `:8443`; omarchy root `302` → `/login?next=%2F`, `/api/status` **1.1.2** release 2026.12.31 `overall: ok` — auto-updated today, `auth_providers ["basic","nous"]`, `:9443/v1/models` 200). Roster: omarchy active (direct 169.150.154.186:41642), chriss-s10 online; **MacBook offline, last seen 23 h ago** (online 12-30; laptop asleep, not a failure); pixel-fold-1 offline 1 d, surface-duo-2 offline 4 d (12-27), pixel-fold offline 17 d (12-14); no always-on device dropped. **Still open (device-side):** MacBook `100.81.37.77:8091` federation unreachable (host offline this run). **Still open (day ~39):** loop step 3's "443 → 8091" is stale topology (443 → 8788 pet proxy → `502`; 8091 is the live gateway); serve config untouched per the hold point.

**vps checks 2027-01-01 (07:40 UTC):** vps dashboard **1.1.2** (`overall: ok`, gateway ok / `draining`, dashboard ok with 0 unhandled errors, platforms 2/2 connected, `auth_providers ["drain-secret","nous"]`, `bound_host 0.0.0.0` platform-managed). Container up 2 h 35 m (booted ~05:06 UTC); userspace tailscaled came back on its own at 05:08:53 (pid 1009, SOCKS 1055) — no restart by the run. Serve unchanged: 8443 → 127.0.0.1:9119, 443 → 127.0.0.1:8788 (root `502` through SOCKS, the documented pet-proxy gap). OAuth offered: SOCKS `302` → `/auth/login?provider=nous&next=%2F` (`server: uvicorn`). Disk 43 % used / 54 G free. **Recurring, day 3 of this episode:** control-plane map stale since the 05:06 boot — `Health` "hasn't received a network map from the coordination server in 2m10s" + "Unable to connect to the Tailscale coordination server…", `Self.Online: false`; data path fine both ways (SOCKS 302 on `:8443`; omarchy root `302` → `/login?next=%2F`, `/api/status` **1.1.2** release 2026.12.31 `overall: ok`, `auth_providers ["basic","nous"]`; `omarchy:8091/v1/models` 200). Roster: omarchy active (direct 169.150.154.186:41642), **christophers-macbook-pro online again** (active, direct — was offline 23 h on 12-31), chriss-s10 online; pixel-fold-1 offline 2 d, surface-duo-2 offline 4 d (12-27), pixel-fold offline 18 d (12-14); no always-on device dropped. **Still open (device-side):** MacBook `100.81.37.77:8091` still refuses (`000` through SOCKS) despite the host being online — federation still off. **Still open (day ~40):** loop step 3's "443 → 8091" is stale topology (443 → 8788 pet proxy → `502`; 8091 is the live gateway); serve config untouched per the hold point.

`hermes-vps` (100.110.215.46) was the previous authority. It is **offline** and no longer
referenced by any device; the authority moved to `omarchy` because that is the always-on box
with the GPUs. Do not point devices at the vps.

## Devices on the tailnet

| Device | Tailscale IP | OS | Role | State |
|---|---|---|---|---|
| omarchy | 100.68.42.68 | linux (Xeon E5-2620 v4, 377 GB RAM, 2× RTX 3090 24 GB, 17 TB) | **authority** + TurboFit node (inkling-2-mini-sq-15 :8083, qwen3.8-flash-next) | online |
| macbook-pro | 100.81.37.77 | macOS (M1 Pro, 32 GB) | client + TurboFit node (Cyber-Tiel-Coder-35B-A3B Q4_K_XL on :11606) | offline, last seen 18:42 2026-12-25 (laptop asleep; was online 12-24) — its gateway on `:8091` still accepts no connections (`000` from omarchy 2026-12-24), and omarchy has stopped advertising the federated model as a result |
| pixel-fold | 100.112.244.67 | android (GrapheneOS, Google profile) | client — Hermes mobile app + Tailscale installed 2026-11-29 | **offline since 2026-12-14** (10 d, phone-side absence) |
| pixel-fold-1 | 100.118.55.76 | android | client — second profile on the Fold | online (no direct path), 2026-12-24 |
| android-s10 (chriss-s10) | 100.93.96.90 | android | client | **online** again, 2026-12-25 (was offline 44 d to 12-24) |
| surface-duo-2 | 100.79.15.54 | android | client | **online** (no direct path; back on the tailnet since 2026-12-23) |
| hermes-vps | 100.110.215.46 | linux (userspace tailscaled) | retired authority | offline |

## TurboFit federation (verified 2026-11-29)

Each node runs the same gateway; peers are declared with `TURBOFIT_PEERS` (host:port,
comma-separated) or discovered via `turbofit_runtime.tailnet.discover_turbofit_peers()`.

- omarchy `~/.config/turbofit/controller.env`: `TURBOFIT_PEERS=100.81.37.77:8091`
- macbook gateway started with `TURBOFIT_GATEWAY_HOST=100.81.37.77` and
  `TURBOFIT_PYTHON=~/turbofit/.venv/bin/python` (system python3 is 3.9 — the gateway needs 3.10+)
- `GET :8091/v1/models` on omarchy lists `100.81.37.77/cyber-tiel-coder-35b-a3b` (source: remote,
  role: main) next to the local `inkling-2-mini-sq-15` and `qwen3.8-flash-next-iq2_xs`
- Real completion through the remote model, run from omarchy:
  `model: cyber-tiel-coder-35b-a3b` → content `FEDERATION OK`

**Outage 2026-12-16 17:46:26 → 2026-12-24, now resolved.** The stop was clean
("campaign-safe API continuity", `Result=success`, `ExecMainStatus=0`); by
2026-12-24 `turbofit-gateway` is active again as a **user** unit and 8091 (gateway)
/ 8095 (llama-server) listen on omarchy, `:9443/v1/models` 200 with `qwen4-35b-a3b`
local + `auto`. Note `systemctl is-active` (system scope) still reports
`inactive` for these — check `systemctl --user`.

**Still open (device-side):** the MacBook's gateway on `100.81.37.77:8091` refuses
(`000` from omarchy 2026-12-24) even though `TURBOFIT_PEERS=100.81.37.77:8091` is
still set, so omarchy **no longer advertises** `100.81.37.77/cyber-tiel-coder-35b-a3b`
in its model list — the unreachable peer is filtered out of `/v1/models`.

## Profile topology (current gap)

| Host | Profiles | Served by |
|---|---|---|
| omarchy | `default` only | systemd `hermes-gateway.service` |
| macbook | `default` + 13 bots (anser, klerik, paladin, looker, senter, teknium, weaver, …) | one launchd gateway multiplexing all of them |

The one-gateway-per-host model is already satisfied on both hosts (`hermes gateway migrate
--multiplex --dry-run` reports "already multiplexing" / "only one profile"). **What is not yet
done:** the 13 bot profiles still live on the MacBook. One box means moving them to `omarchy`
and leaving the MacBook as a thin client — sessions were wiped 2026-11-29 (backups under
`~/hermes-backups/`), so there is nothing left to migrate but config/skills/memory.

## Onboarding a device

1. Confirm it is on the tailnet: `tailscale status` shows it, and it resolves
   `omarchy.tail6ff78b.ts.net`.
2. Open **https://omarchy.tail6ff78b.ts.net/** and sign in with the Nous account. Send one message.
3. Desktop app: point the connection at `omarchy` (`connections.json` `primary`/`lastUsed`), never
   start a local agent against a copied home.
4. Phone (Hermes mobile app, self-hosted): `Direct` → `https://omarchy.tail6ff78b.ts.net` →
   sign-in method `Browser` (the app opens the dashboard's own sign-in page and captures the token).
5. Verify sameness three ways: a message sent on the device appears in the authority's sessions; a
   skill created on desktop is listed on the phone; one bot's chat history matches on both.
6. Record the device in this file with the date verified.

## Phone gotcha (GrapheneOS, 2026-11-29)

Tailscale's VpnService, once its consent dialog is accepted but before login completes, can leave
apps without working DNS while `adb shell` still resolves fine (shell bypasses the VPN). Force-stop
`com.tailscale.ipn` before using a browser for the login, and treat "browser cannot resolve but ping
works" as the VPN half-state, not a broken network.
