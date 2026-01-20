param(
  [string]$branch = "feat/alerts-notifications-frontend",
  [string]$message = "feat: alerting, notifications, frontend panel, CORS, CI, tests"
)

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
  Write-Error "Git not found. Please install Git and re-run this script."
  exit 1
}

$s = & git status --porcelain
if ($s) {
  & git checkout -b $branch
  & git add -A
  & git commit -m $message
  & git push -u origin $branch
  Write-Output "Pushed branch $branch to origin."
} else {
  Write-Output "No changes to commit."
  & git rev-parse --abbrev-ref HEAD
  & git remote -v
}
