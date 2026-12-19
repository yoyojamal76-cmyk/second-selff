# SECOND SELF
A minimal supervised-autonomy personal command center with a mobile-friendly web interface.

## Deploy on Render
1. Push the project files (not only this ZIP) to GitHub.
2. In Render, choose **New + → Blueprint** and select the repository.
3. Review the service and its paid plan before creating it. This blueprint uses the Starter plan.
4. Deploy, then open the service URL on your iPhone.
5. Copy the `APP_ACCESS_TOKEN` value from Render's environment settings and enter it in the app.

## Local run
```bash
pip install -r requirements.txt
APP_ACCESS_TOKEN=replace-with-a-long-random-secret uvicorn app.main:app --reload
```

## Current limitations
- Prototype data is held in process memory and resets on restart.
- No external email, calendar, financial, or messaging actions are connected.
- Approval requests are recorded only; they do not execute external actions.
- Use a unique strong access token. This is an MVP, not a production-hardened system.
