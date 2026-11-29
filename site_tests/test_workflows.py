from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_pages_deployment_retries_transient_artifact_lookup_failure():
    workflow = (ROOT / ".github" / "workflows" / "site.yml").read_text()

    assert "id: deploy\n        continue-on-error: true" in workflow
    assert "if: steps.deploy.outcome == 'failure'\n        run: sleep 30" in workflow
    assert "id: deploy_retry" in workflow
    assert workflow.count("artifact_name: github-pages-${{ github.run_id }}-${{ github.run_attempt }}") == 2
    assert workflow.count("steps.deploy.outputs.page_url || steps.deploy_retry.outputs.page_url") == 2
