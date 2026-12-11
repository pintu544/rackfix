import csv, json, pathlib
# 60 gold incidents: 10 per 6 core classes. Provenance: hand-written reproduced patterns
# based on documented Vercel/Render/Node error formats (sanitized, no real user logs).
classes = {
 "missing-env-var": {
  "fix":"Add the named variable in the platform Environment settings for the correct scope (Preview/Production), check NEXT_PUBLIC_/VITE_ prefix for browser use, then redeploy — env changes do not apply to existing deployments.",
  "logs":[
   ("Vercel","Error: Missing required environment variable: DATABASE_URL\n at validateEnv (lib/env.ts:12)\nBuild failed"),
   ("Vercel","Error: NEXT_PUBLIC_SUPABASE_URL is not defined\nFailed to compile\nCollecting page data ..."),
   ("Render","KeyError: 'STRIPE_SECRET_KEY'\n  File \"app.py\", line 18, in <module>\n==> Build failed"),
   ("Render","Error: environment variable JWT_SECRET is required but was not provided\nNode.js v20.11.0"),
   ("Vercel","TypeError: Cannot read properties of undefined (reading 'startsWith')\nprocess.env.OPENAI_API_KEY is undefined\nBuild error occurred"),
   ("Render","panic: missing env var REDIS_URL\n==> Exited with status 1"),
   ("Vercel","Error: Missing RESEND_API_KEY. Set it in your environment.\nGenerating static pages (3/12) failed"),
   ("Render","ValueError: DATABASE_URL environment variable not set\n==> Deploy failed"),
   ("Vercel","[Error] Env var validation failed: MONGODB_URI: Required\n at createEnv"),
   ("Render","Error: No value found for config key 'AWS_SECRET_ACCESS_KEY' (environment variable missing)"),
  ]},
 "node-version": {
  "fix":"Pin the Node version the project needs: set engines.node in package.json (and .nvmrc), choose the same major version in platform settings, then redeploy.",
  "logs":[
   ("Vercel","error @vitejs/plugin-react@5.0.0: The engine \"node\" is incompatible with this module. Expected version \"^20.19.0 || >=22.12.0\". Got \"18.20.4\""),
   ("Render","error next@15.2.0: The engine \"node\" is incompatible. Expected \">=18.18.0\". Got \"16.20.2\""),
   ("Vercel","SyntaxError: Unexpected token '??=' \nNode.js v14.21.3\nBuild failed"),
   ("Render","npm WARN EBADENGINE Unsupported engine { package: 'prisma@6.0.0', required: { node: '>=18.18' }, current: { node: 'v16.20.0' } }"),
   ("Vercel","Error: Node.js version 18.x is deprecated. Please upgrade to 20.x or 22.x in Project Settings."),
   ("Render","ReferenceError: fetch is not defined\nNode.js v16.20.2\n==> Exited with status 1"),
   ("Vercel","error tailwindcss@4.0.0: The engine \"node\" is incompatible with this module. Expected \">=20.0.0\". Got \"18.19.0\""),
   ("Render","SyntaxError: Cannot use import statement outside a module\nNode.js v12.22.9"),
   ("Vercel","Unsupported Node.js version: v18.17.0. Next.js requires >=18.18.0"),
   ("Render","Error [ERR_REQUIRE_ESM]: require() of ES Module not supported\nNode.js v16.14.0"),
  ]},
 "lockfile-mismatch": {
  "fix":"Regenerate and commit the lockfile with the same package manager used in CI (npm install / pnpm install / yarn install locally), commit package.json + lockfile together, then redeploy.",
  "logs":[
   ("Vercel","npm error code EUSAGE\nnpm error `npm ci` can only install packages when your package.json and package-lock.json are in sync."),
   ("Render","error Your lockfile needs to be updated, but yarn was run with `--frozen-lockfile`."),
   ("Vercel","ERR_PNPM_OUTDATED_LOCKFILE Cannot install with \"frozen-lockfile\" because pnpm-lock.yaml is not up to date with package.json"),
   ("Render","npm error Invalid: lock file's react@18.2.0 does not satisfy react@19.0.0"),
   ("Vercel","error: lockfile had changes, but lockfile is frozen (bun install --frozen-lockfile)"),
   ("Render","npm ci failed: package-lock.json and package.json are out of sync. Missing: zod@3.23.8 from lock file"),
   ("Vercel","ERR_PNPM_LOCKFILE_CONFIG_MISMATCH Cannot proceed with the frozen installation. The current \"patchedDependencies\" configuration doesn't match"),
   ("Render","yarn install v1.22\nerror Your lockfile needs to be updated, but yarn was run with `--frozen-lockfile`."),
   ("Vercel","npm error `npm ci` can only install when package.json and package-lock.json are in sync. Invalid: lock file's next@14.2.3 does not satisfy next@15.0.0"),
   ("Render","ERR_PNPM_OUTDATED_LOCKFILE specifiers in the lockfile ({\"axios\":\"^1.6.0\"}) don't match specs in package.json ({\"axios\":\"^1.7.0\"})"),
  ]},
 "module-not-found": {
  "fix":"Check the import path and casing, confirm the package is in dependencies (not only devDependencies if needed at runtime/build), install it, commit package.json + lockfile, redeploy.",
  "logs":[
   ("Vercel","Module not found: Can't resolve 'axios' in '/vercel/path0/src/lib'\nBuild failed"),
   ("Render","Error: Cannot find module 'express'\nRequire stack: /opt/render/project/src/server.js\ncode: 'MODULE_NOT_FOUND'"),
   ("Vercel","Module not found: Can't resolve '@/components/Navbar' in '/vercel/path0/app'"),
   ("Render","ModuleNotFoundError: No module named 'fastapi'\n==> Build failed"),
   ("Vercel","Failed to compile. ./src/App.tsx Module not found: Can't resolve 'react-router-dom'"),
   ("Render","Error [ERR_MODULE_NOT_FOUND]: Cannot find package 'dotenv' imported from /opt/render/project/index.js"),
   ("Vercel","Module not found: Can't resolve './utils/formatDate' in '/vercel/path0/lib'"),
   ("Render","ImportError: cannot import name 'Flask' from 'flask' (unknown location)"),
   ("Vercel","Build error: Cannot find module 'tailwindcss' Require stack: postcss.config.js"),
   ("Render","Error: Cannot find module '/opt/render/project/dist/index.js' code: 'MODULE_NOT_FOUND'"),
  ]},
 "build-command-wrong": {
  "fix":"Set the platform Build Command to the project's real build script (check package.json scripts), set Root Directory if the app is in a subfolder, and confirm the output directory matches the framework.",
  "logs":[
   ("Vercel","sh: line 1: vite: command not found\nError: Command \"npm run build\" exited with 127"),
   ("Render","==> Running build command 'npm run build'...\nnpm error Missing script: \"build\""),
   ("Vercel","Error: No Next.js version detected. Make sure your package.json has \"next\" in dependencies. Root Directory may be wrong."),
   ("Render","bash: ./build.sh: No such file or directory\n==> Build failed"),
   ("Vercel","Error: Command \"yarn build\" exited with 1\nerror Command \"build\" not found."),
   ("Render","==> Running build command 'pip install -r requirements.txt'...\nERROR: Could not open requirements file: [Errno 2] No such file or directory"),
   ("Vercel","Build failed: The specified Root Directory \"frontend\" does not exist."),
   ("Render","npm error Missing script: \"start\"\n==> Exited with status 1"),
   ("Vercel","Error: Output Directory \"dist\" is empty. Check your Build Command and Output Directory settings."),
   ("Render","make: *** No targets specified and no makefile found. Stop.\n==> Build failed"),
  ]},
 "start-port-binding": {
  "fix":"Bind to the platform-provided PORT (process.env.PORT) on 0.0.0.0, do not hardcode 3000/localhost, and make sure the start command actually starts a long-running server.",
  "logs":[
   ("Render","==> No open ports detected, continuing to scan...\n==> Port scan timeout reached, no open ports detected"),
   ("Render","Error: listen EADDRINUSE: address already in use :::3000"),
   ("Render","==> Detected service running on port 3000, but expected $PORT (10000)"),
   ("Vercel","Error: listen EADDRINUSE: address already in use 127.0.0.1:3000"),
   ("Render","Server listening on http://localhost:8080\n==> No open ports detected on 0.0.0.0"),
   ("Render","Error: listen EACCES: permission denied 0.0.0.0:80"),
   ("Render","==> Your service is live but returning 502. No open ports detected, continuing to scan"),
   ("Vercel","Error: listen EADDRINUSE: address already in use :::8080"),
   ("Render","App bound to 127.0.0.1:5000 only; platform health check failed: connection refused"),
   ("Render","Error: Port 3000 is already in use by another process. EADDRINUSE"),
  ]},
}
rows=[]
for cls, spec in classes.items():
    for i,(platform,log) in enumerate(spec["logs"],1):
        prompt=f"Diagnose this failed deployment log. Reply with the root-cause class, the evidence line, and the exact fix.\n\nPlatform: {platform}\nLog:\n{log}"
        completion=f"Class: {cls}\nEvidence: {log.splitlines()[0]}\nFix: {spec['fix']}"
        rows.append({"prompt":prompt,"completion":completion,"class":cls,"platform":platform,"provenance":"hand-written reproduced pattern from documented platform/Node error formats; sanitized; not a real user log"})
pathlib.Path("data/gold.json").write_text(json.dumps(rows,indent=2))
with open("data/gold.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=["prompt","completion"]); w.writeheader()
    for r in rows: w.writerow({"prompt":r["prompt"],"completion":r["completion"]})
print(len(rows), {c:sum(1 for r in rows if r['class']==c) for c in classes})
