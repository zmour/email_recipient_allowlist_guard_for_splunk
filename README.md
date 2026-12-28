# Email Recipient Allowlist Guard for Splunk

**Download:** [email-recipient-allowlist-guard-for-splunk_110.tgz](https://github.com/zmour/email_recipient_allowlist_guard_for_splunk/releases/latest)

Version 1.1.0 - Author: Ali Zemour (ali.zemour@gmail.com)

Any user who can schedule a search can e-mail results anywhere. This app lists every recipient of every alert, report and scheduled PDF, and of ad hoc `sendemail` searches, checks each one against your allowed domains and blocked addresses (and against the `allowedDomainList` of the email alert action), alerts on new violations and removes recipients or disables the e-mail action in dry run.

## Installation
Install from Splunkbase (or *Apps > Install app from file*) on the search head. The app works right after installation: there is nothing to configure, every page detects the data it needs.

Splunk Cloud Platform (Victoria or Classic) or Splunk Enterprise 9.2+. Install on the search head; nothing to configure.

## Pages
- **Overview**: flow map owners → objects → domains, violations
- **Rules**: allowed and blocked
- **Fix**: remove recipients, dry run
- **sendemail**: ad hoc e-mails

## How to use it
1. Add your allowed domains on *Rules* (e.g. your company domains).
2. Read the violations on the overview.
3. Fix them on *Fix* (dry run first).
4. Enable both alerts.

### Alerting
Every alert ships **disabled**. Open *Settings > Searches, reports, and alerts*, enable the ones you need and add actions:
- **Email**: built in, set the recipients.
- **Microsoft Teams**: use the built-in *Webhook* action with a Teams workflow URL.
- **ServiceNow event or incident**: install the *Splunk Add-on for ServiceNow* and add its *ServiceNow Event Integration* or *ServiceNow Incident Integration* action.

### Requirements and compatibility
Splunk Enterprise 9.2+ and Splunk Cloud Platform. The 3D flow map panel needs Dashboard Studio support for custom visualizations (Splunk Cloud 10.1.2507+ / Enterprise 10.2+); on older versions only that panel stays empty.

### Support
Developer supported. Contact: ali.zemour@gmail.com

## Third-party software
three.js (MIT), see LICENSES/three.js-LICENSE.txt.
Splunk Enterprise SDK for Python (Apache 2.0), vendored in lib/splunklib.

## Release notes

### 1.1.0
- New icons.

## License

Apache-2.0. Bundled libraries keep their own license.
