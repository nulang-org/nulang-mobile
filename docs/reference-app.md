# Native reference application acceptance (not implemented)

Use one small task-list application with shared NuLang source and actual interpreter-produced snapshots/patches. Render a list, detail and edit form using native SwiftUI and Compose controls. Both hosts must execute the same artifact and canonical action IDs, not a duplicated native business logic implementation.

Required acceptance:
- Build the same frozen .nbc artifact once with declared capabilities and verified manifest.
- Start each real native host and validate the canonical initial snapshot.
- Add, edit and complete a task through a compiler-authorized client action; assert native UI state and canonical revision advance.
- Reject an unknown action, wrong placement, stale revision, invalid UTF-8, malformed wire payload and duplicate event binding without partial state mutation.
- Cover background/foreground and teardown/recreate; test permitted device capability access and denial.
- Demonstrate offline operation using only explicitly authorized local state; avoid unsupported persistence or sync claims.
- Record actual device/simulator OS and ABI, app and runtime hashes, acceptance logs, and screenshots or screen recording. No fixture-only or simulated host can replace real native evidence.

A complete reference implementation is not present at this stage; this document defines its promotion contract.
