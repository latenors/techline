# Fieldnotes · Preview a guide locally

Fictional runbook · Use a disposable directory with a single public index.html file. Requires Python 3 and a browser. These steps describe a test, not a deployment.

## Request path

```mermaid
sequenceDiagram
    participant B as Browser
    participant S as Local server
    B->>S: GET /index.html
    S-->>B: HTML response
```

## Procedure

> [!warning] Scope
> Use a dedicated public preview directory. Never serve your vault or a folder containing credentials.

1. Verify the current directory contains only the sample page.
2. Start the server from that directory.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

3. Visit `http://127.0.0.1:8000/index.html`. Check the page at both narrow and desktop widths.

## Verification and recovery

| Symptom | Check | Recovery |
| --- | --- | --- |
| Address in use | Confirm the port | Choose a free port and update the URL |
| Page missing | Check the exact filename | Stop the server and correct the directory |

- [ ] Record the visible heading and viewport width.
- [ ] Stop the server with Ctrl+C and confirm the preview is unavailable.

If the content differs from the approved copy, stop the test and send the editor the filename and build date.
