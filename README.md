# Roblox 3D Cloud Render Starter — Android + Claude Website

## Status and honest scope
This is a starter integration, not a deployed service. It contains:
- A stateless Remote MCP endpoint for Cloudflare Workers.
- A GitHub Actions workflow that installs Blender + FFmpeg and renders a short procedural Roblox-style 3D clip.
- A Blender Python scene builder.
- A Claude Skill add-on.

It does not create an account, deploy a Worker, create a GitHub repository, configure secrets, or connect Claude on your behalf. Those steps require you to sign in to your own accounts.

The first render is a proof-of-pipeline: a simple block character, ground, props, title, lighting, and short movement. It is not yet a full cinematic episode with generated voice, detailed character rigging, lip-sync, or complex AI-generated locations.

## Why this free architecture
- Claude Website can connect to remote MCP servers over public HTTPS. Free Claude accounts currently support one custom connector. See Anthropic's custom connector guide.
- Cloudflare Worker handles only MCP requests and GitHub API calls; it does not run Blender. Workers Free has strict CPU/memory/runtime limits and is not suitable for Blender rendering.
- GitHub Actions runs Blender headlessly. Standard GitHub-hosted runners are currently free for public repositories. Public repo source code is visible to everyone. Private repos have included quotas and may incur charges.
- Use only test scenes and no private assets in a public repository.

## Part A — Create the GitHub render repository (Android browser)
1. Sign in at https://github.com.
2. Create a **public** repository named `roblox-blender-render`.
3. Upload the contents of the `github-render-repo` folder from this ZIP, preserving folders:
   - `.github/workflows/render.yml`
   - `blender/scene.py`
4. Ensure the default branch is `main`.
5. Open the repository's Actions tab and enable workflows if GitHub asks.
6. Test the workflow manually: Actions → Blender Cloud Render → Run workflow. For `scene_spec`, paste:
   `{"title":"Tes Render","description":"Simple Roblox scene","background_color":"#AFC4D5","character":{"name":"Teo","shirt_color":"#202633","pants_color":"#151515","skin_color":"#C98E62"},"props":[{"type":"cube","name":"Meja","location":[-1,1,0.5],"scale":[1.5,0.8,1],"color":"#98704A"}]}`
   Duration: `3`.
7. Wait for the run to finish. Open the run → Artifacts → download `roblox-render-output`. Confirm the MP4 plays.

## Part B — Create a GitHub fine-grained token
1. GitHub → Settings → Developer settings → Personal access tokens → Fine-grained tokens.
2. Generate token restricted to repository `roblox-blender-render`.
3. Repository permissions: Actions = Read and write; Contents = Read-only.
4. Copy token once and keep it private. Never paste it into a Claude prompt, Skill file, public repo, or chat.
5. If GitHub's UI offers an expiry, choose a short expiry and rotate when needed.

## Part C — Deploy Cloudflare Worker
1. Sign in at https://dash.cloudflare.com.
2. Open Workers & Pages → Create → Worker. Name it `roblox-blender-mcp`.
3. Open Edit code and replace the starter code with `cloudflare-worker/worker.js` from this ZIP.
4. Save and Deploy.
5. In Worker Settings → Variables and Secrets, add:
   - Secret `MCP_BEARER_TOKEN`: create a long random secret (32+ characters). Save it privately.
   - Secret `GITHUB_TOKEN`: your fine-grained GitHub token.
   - Variable `GITHUB_OWNER`: your GitHub username.
   - Variable `GITHUB_REPO`: `roblox-blender-render`.
   - Variable `GITHUB_WORKFLOW`: `render.yml`.
   - Variable `GITHUB_REF`: `main`.
6. Redeploy if requested.
7. Test `https://YOUR-WORKER.YOUR-SUBDOMAIN.workers.dev/health` in browser. It should show `ok:true`.
8. MCP endpoint is `https://YOUR-WORKER.YOUR-SUBDOMAIN.workers.dev/mcp`.

## Part D — Add MCP connector to Claude Website
1. Claude → Customize → Connectors → Add custom connector.
2. Name: `Roblox Blender Render`.
3. URL: your Worker URL ending in `/mcp`.
4. Select API key / Bearer authentication if Claude detects it.
5. Send header as `Authorization: Bearer YOUR_MCP_BEARER_TOKEN`.
6. Save and connect. Enable it in the chat's connector menu.
7. Claude Free currently allows one custom connector. If the menu differs, consult Anthropic's current connector help page.

## Part E — Test from Claude
Ask:
"Gunakan connector Roblox Blender Render. Buat scene_spec JSON yang valid untuk satu karakter Roblox blocky di ruang kelas sederhana, durasi 3 detik. Panggil render_roblox_scene. Setelah itu, periksa dengan check_render sampai selesai."

After the tool says the workflow was triggered, wait a few minutes and ask Claude to call `check_render`. When GitHub Actions succeeds, open the run URL and download the artifact.

## Security
- Never share your GitHub token or MCP bearer secret.
- Do not use a public repository for confidential stories, private models, or licensed assets.
- The Worker validates the scene as JSON and passes data to a fixed Blender script; it does not execute arbitrary Python submitted by Claude.
- Restrict GitHub token to one repository and only the required permissions.
- Rotate/revoke tokens if exposed.
- The MCP endpoint is protected by bearer token. Treat the URL and token as credentials.

## Limits
- GitHub runner render time and storage are finite. 720x1280, 24 fps, 3–15 seconds is intentionally conservative.
- This setup is free under the current public-repository standard runner policy, but provider terms/quotas can change.
- Cloudflare Worker Free has a CPU limit intended for lightweight requests, which is why Blender runs in GitHub Actions instead.
- GitHub artifact retention in this workflow is 3 days. Download the MP4 promptly.
- This is a first working render pipeline, not a GPU farm. Longer scenes, high-resolution output, multiple shots, advanced rigging, voice generation, and large assets may require paid compute or separate tools.
