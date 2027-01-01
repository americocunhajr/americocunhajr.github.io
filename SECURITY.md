# Security policy

Please report security issues privately using the repository's Security tab if private vulnerability reporting is enabled, or contact the site owner through the contact details on https://americocunha.org/. Do not include credentials or sensitive information in public issues.

## Maintainer checklist

- Keep HTTPS enforcement and verified custom domain enabled.
- Use passkeys or security keys and store recovery codes offline. Review authorized tokens, applications and deploy keys periodically.
- Require a successful website validation check before merging into the publishing branch. Block force pushes and branch deletion. Use a pull request and keep the previous known-good commit.
- Review dependency updates, regenerate the JavaScript bundle only after review, and test both language versions, research pages and educational applications.
- If an incident is suspected: revoke exposed credentials, inspect account and repository activity, restore a verified known-good commit through the normal deployment process, and verify the live site and DNS before resuming updates.
- Review third-party resource integrity pins and update them only after obtaining and testing the new version.
- Full response-header CSP, HSTS, and edge controls must be implemented at the hosting edge, with route-specific testing before enforcing restrictions.
