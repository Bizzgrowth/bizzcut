import json, sys, urllib.request
env = dict(l.split("=", 1) for l in open("repo/.env").read().splitlines() if "=" in l and not l.startswith("#"))
r = urllib.request.Request(f"http://localhost:3010/api/v1/accounts/{env['CHATWOOT_CUENTA_ID']}/inboxes/1/set_agent_bot", method="POST",
    data=json.dumps({"agent_bot": None if sys.argv[1] == "quitar" else 1}).encode(), headers={"api_access_token": env["CHATWOOT_TOKEN"], "content-type": "application/json"})
print(urllib.request.urlopen(r).status)
