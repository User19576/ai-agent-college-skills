# Filesystem and Share Evidence (OpenClaw)

Use when reviewing permissions, ownership or network-share claims. These are interpretation rules, not proof a learner's filesystem/share has been tested. Read current evidence with OpenClaw `read`/`view_image` as available; do not execute lab commands merely to review a report or supply assessed explanatory paragraphs.

## Review sequence

1. Identify the exact object, VM and invocation. `ls -ld DIRECTORY` lists the directory itself, not its children. Separate learner-reported execution, intended command scope and screenshot-confirmed results. OpenClaw's `ls` tool is a directory inventory, not the shell command's mode/ownership output.
2. Interpret the mode: leading `d` in `drwxrwxrwx` identifies a directory; an ordinary mode-777 file displays `-rwxrwxrwx`. The leading character is not a permission bit. Read visible owner/group separately; do not infer them from the mode.
3. Separate directory and file semantics. Directory `r` allows listing names, `w` concerns modifying entries subject to other checks, and `x` permits search/traversal. File `x` concerns execution; directory traversal alone does not make child files executable. ACLs, mount options and other checks can still limit operations.
4. Recursive `chmod`/`chown` concern existing reached objects, not automatic inheritance for objects created later. Credit the reported command without claiming a directory-only screenshot proves every child's mode/owner. Execution errors and unshown outcomes remain limits, not successful changes.
5. Matching modes, ownership or file contents on server/client directory views do not alone establish an NFS mount, export configuration or a remote edit. Request learner-captured mount-source output, such as `findmnt -T PATH`, only for a genuine unresolved requirement/claim. Do not expand an agreed directory-permissions review into a mount audit or run the command yourself under review-only permission.
6. Report the smallest evidence-based correction. Keep command intent and visible outcome together; do not demand recursive listings when the agreed scope is directories and no individual-file verification is claimed. Unshown child outcomes and future inheritance remain unverified without turning them into new requirements.

## Verification

Every finding names the actual command/output, object and scope. Apply these distinctions to supplied evidence before reporting a coursework result. Preserve original images; no directory listing or reviewed source establishes successful filesystem/share execution or submission.
