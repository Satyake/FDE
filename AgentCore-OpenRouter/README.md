# OpenRouter claim review on AWS AgentCore

This example streams a LangChain agent's response to a synthetic flight delay claim. AgentCore hosts the Python application and supplies the credential through AgentCore Identity. The app sends the prompt to OpenRouter using `openai/gpt-6-luna`. Use fictional data. AWS and OpenRouter usage can incur charges.

The project name is `openrouterclaims` and the runtime is `agent`. Deploying this folder creates a separate stack from `undercoverlab`. To update an existing lab, run the deployment commands from that lab's directory instead.

## First setup

Use PowerShell 7, Node.js 22+, AWS CLI with a configured profile and region, Python and uv. Run the following from the FDE repository root. Check the account and region before creating resources.

~~~powershell
Set-Location .\AgentCore-OpenRouter
npm install -g @aws/agentcore@1.0.0-rc.5
agentcore --version
aws sts get-caller-identity
aws configure list
uv sync --project app/agent --locked
npm ci --prefix agentcore/cdk
if (!(Test-Path agentcore/aws-targets.json)) {
    '[]' | Set-Content agentcore/aws-targets.json -Encoding utf8
}
~~~

The empty targets file lets the CLI create the default target on first deployment. Keep that file and the generated deployment state local.

## Configure the OpenRouter key

The provider is already declared in [agentcore.json](agentcore/agentcore.json). For a fresh clone, create the ignored local file once. The following command prompts without echoing the key. It writes a local plaintext secret, so protect this file and never commit it.

~~~powershell
if (Test-Path agentcore/.env.local) { throw 'Existing settings found. Preserve them and skip this step.' }
$key = Read-Host 'OpenRouter API key' -MaskInput
if (!$key) { throw 'A key is required' }
"AGENTCORE_CREDENTIAL_OPENROUTER=$key" | Set-Content agentcore/.env.local -Encoding utf8
Remove-Variable key
~~~

The deployed app reads `AGENTCORE_CREDENTIAL_OPENROUTER_NAME` and calls `@requires_api_key` inside the request flow. The runtime variable holds the provider name. Keep the actual key out of Python and JSON.

## Build, check and deploy

Run these from the folder containing `agentcore/` and `app/`. Stop if a command fails.

~~~powershell
agentcore build
$stage = 'agentcore/.cache/agent/staging'
if ((Get-FileHash app/agent/main.py).Hash -ne (Get-FileHash "$stage/main.py").Hash) { throw 'Stale staged code' }
if (!(Test-Path "$stage/langchain_openai/__init__.py")) { throw 'Missing langchain-openai' }
Select-String -Path "$stage/main.py" -Pattern 'model=luna|openrouter.ai'
~~~

After both checks pass and the output shows the OpenRouter model wiring, deploy and verify the target.

~~~powershell
agentcore deploy --target default
agentcore status --target default
~~~

## Invoke and inspect the stream

~~~powershell
agentcore invoke --runtime agent --payload '{"prompt":"Reply with READY."}'
agentcore invoke --runtime agent --payload '{"prompt":"CLM9001: A Chicago to Boston flight was cancelled. The next flight left the following evening. The traveller requests $1180 and reports four receipts. Hotel $520, meals $180, taxi $240. The plan covers reasonable expenses after 12 hours up to $1500. Identify missing evidence and recommend a next step."}'
agentcore log runtime --name agent --since 15m
~~~

The three amounts total $940. A useful response flags the missing fourth receipt and the $240 difference. Check the streamed data for errors even when HTTP status is 200. An empty payload fails validation because the app requires a nonempty `prompt`.

## Useful commands

Run these individually as needed. To add a dependency, target the agent project so its lockfile changes. Rebuild and redeploy after changes.

~~~powershell
uv add --project app/agent langchain-openai
uv run --project app/agent python -c "import langchain_openai; print('Import OK')"
agentcore log runtime --name agent --tail
~~~

For a **new project only**, scaffold from a parent directory. Register the provider only if it is missing. This example assumes the new project's ignored local environment file contains OPENROUTER_API_KEY.

~~~powershell
agentcore create --name hellolab --template agent-python-minimal
Set-Location hellolab
node --env-file=.env -p "process.env.OPENROUTER_API_KEY" | agentcore add credentials api-key --name OpenRouter --api-key -
~~~

## Troubleshooting

- **Anthropic or ConverseStream error** — Check the active folder, account and target. The packaged entrypoint should pass `model=luna` to `create_agent`. Check the runtime version after redeployment.
- **Missing messages** — Keep the custom claim state derived from AgentState.
- **Missing provider name** — Verify the OpenRouter credential declaration and the runtime environment. Running main.py directly requires the AgentCore identity context for credential retrieval.
- **Conversation history** — InMemorySaver is process-local. A runtime restart can clear it.

## Remove the lab

Only run these commands when retiring this entire project. Confirm the target first. The remove command empties the local resource declarations. Deploying the empty configuration requests deletion of the target stack. Review the confirmation before proceeding.

~~~powershell
agentcore status
agentcore remove all
agentcore deploy --target default
~~~
