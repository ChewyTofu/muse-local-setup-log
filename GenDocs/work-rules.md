# Work Rules

[한국어](work-rules.ko.md)

> This project was built 100% by AI.

## Polling for status

When there is no direct completion signal and a file or build status must be checked repeatedly, do not start with a long wait.
Increase the interval between checks in this order: 2, 3, 5, 8, 12, 18, 25, 35, 50, and 60 seconds.
After that, repeat every 60 seconds.

This avoids making a job that finishes in a few seconds look slow, while reducing the number of checks for a long-running job.
