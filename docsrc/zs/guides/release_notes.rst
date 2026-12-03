.. _release-notes:

Release Notes
=============

Zscaler Python SDK Changelog
----------------------------

1.11.6 (December 3 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes
---------

(`#620 <https://github.com/zscaler/zscaler-sdk-python/pull/620>`_) - Fixed `response.next()` returning raw dicts instead of model objects after the first page on list functions across ZIA, ZPA, ZCC, ZCell, ZTB and ZIdentity (e.g. `zia.locations.list_locations`). Reported in (`#619 <https://github.com/zscaler/zscaler-sdk-python/pull/619>`_).
  - **Behavior change:** code that read later pages as dicts with camelCase keys (e.g. `item["upBandwidth"]` or `item.get("upBandwidth")`) should use snake_case attributes (`item.up_bandwidth`) or `item.as_dict()`. For the ZCC admin user, admin role, fail-open policy, forwarding profile and web app service list functions, `response.get_results()` now also returns model objects.

(`#620 <https://github.com/zscaler/zscaler-sdk-python/pull/620>`_) - Fixed ZIA `audit_logs.create()` and `audit_logs.cancel()` sending requests to a malformed URL. Both built the endpoint from an f-string that ended with a stray double quote (`/auditlogEntryReport"`), and `format_url()` only joins and strips lines, so the quote was carried into the path. `requests` percent-encodes it, so `POST` and `DELETE` were sent to `/zia/api/v1/auditlogEntryReport%22` and answered by the gateway with a `404`. `audit_logs.get_status()` and `audit_logs.get_report()` were not affected.

(`#620 <https://github.com/zscaler/zscaler-sdk-python/pull/620>`_) - Fixed every ZIA `audit_logs` method returning a bare value instead of the `(result, response, error)` tuple declared by its `APIResult` annotation. All four methods returned a bare `None` on failure, so a failing call could not be told apart from a successful empty one and unpacking it raised `TypeError: cannot unpack non-sequence NoneType object`. That is what hid the malformed URL above: the `404` was discarded and the caller saw only `None`. The methods now return `(None, None, error)` when the request cannot be built, `(None, response, error)` when the API returns an error, and `(result, response, None)` on success, matching every other ZIA resource.

(`#620 <https://github.com/zscaler/zscaler-sdk-python/pull/620>`_) - Fixed ZIA `audit_logs.cancel()` raising `AttributeError: 'ZscalerAPIResponse' object has no attribute 'status_code'` on success. The response object exposes `get_status()` and has no `status_code` attribute, so cancelling a report failed even once its URL was corrected. `cancel()` now returns the response in the tuple, and the status code is available through `response.get_status()`.

(`#620 <https://github.com/zscaler/zscaler-sdk-python/pull/620>`_) - ZIA `audit_logs.create()` now returns the response body rather than only the status code, so the `statusId` the API returns for a started export (`{"status":"EXECUTING","statusId":"..."}`) reaches the caller.

1.11.5 (November 10 2026)
---------------------------
Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements
------------

(`#610 <https://github.com/zscaler/zscaler-sdk-python/pull/610>`_) - Added ZIA `nss_servers.nss_download_certificate(nss_id, output_file=None)` to download the SSL certificate ZIP file of an NSS server (`GET /nssDownload/{nssId}`). The function returns the file as bytes, optionally saves it to `output_file`, and returns API errors instead of treating an error body as the certificate.


(November 10 2026)
---------------------------

1.11.4 (November 10 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements
------------

(`#610 <https://github.com/zscaler/zscaler-sdk-python/pull/610>`_) - Added ZIA `nss_servers.nss_download_certificate(nss_id, output_file=None)` to download the SSL certificate ZIP file of an NSS server (`GET /nssDownload/{nssId}`). The function returns the file as bytes, optionally saves it to `output_file`, and returns API errors instead of treating an error body as the certificate.


1.11.3 (October 13 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes
---------

(`#602 <https://github.com/zscaler/zscaler-sdk-python/pull/602>`_) - TLS verification (`sslContext`) is now only honored when passed to the client constructor; it is ignored in `zscaler.yaml` files. The SDK logs a warning whenever TLS verification is disabled.

(`#602 <https://github.com/zscaler/zscaler-sdk-python/pull/602>`_) - The SDK now logs a warning when it applies a `zscaler.yaml` from the current working directory.

(`#602 <https://github.com/zscaler/zscaler-sdk-python/pull/602>`_) - Request and response logs now redact token query parameters such as the sandbox `api_token`.

(`#602 <https://github.com/zscaler/zscaler-sdk-python/pull/602>`_) - Removed the non-functional `testing.disableHttpsCheck` option and documented `sslContext` in the configuration reference.

(`#602 <https://github.com/zscaler/zscaler-sdk-python/pull/602>`_) - Fixed ZIA `bulk_delete_locations`, `bulk_delete_vpn_credentials`, `outbound_email_dlp_rules.get_actions`, `policy_export` and ZPA `get_microtenant_summary` plus seven ZPA `delete_*` functions to always return the documented `(result, response, error)` tuple. Callers unpacking two values must now unpack three. (`Issue #598 <https://github.com/zscaler/zscaler-sdk-python/issues/598>`_)

1.11.2 (October 7 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes
---------

(`#596 <https://github.com/zscaler/zscaler-sdk-python/pull/596>`_) - ZPA `add_connector_group` / `update_connector_group` and `add_service_edge_group` / `update_service_edge_group` now populate the required `enrollment_cert_id` when it is not provided, by looking up the `Connector` or `Service Edge` enrollment certificate respectively. An explicitly passed `enrollment_cert_id` is used as-is. (`Issue #565 <https://github.com/zscaler/zscaler-sdk-python/issues/565>`_)

(`#596 <https://github.com/zscaler/zscaler-sdk-python/pull/596>`_) - Added `enrollment_cert_id` to the ZPA `ServiceEdgeGroup` model.

(`#596 <https://github.com/zscaler/zscaler-sdk-python/pull/596>`_) - Fixed ZIA `cloudappcontrol.list_rules` failing with `KeyError: 0` when a rule has a `cloudAppRiskProfile`; the field is a single object and is now parsed as one. (`Issue #586 <https://github.com/zscaler/zscaler-sdk-python/issues/586>`_)

Enhancements
------------

(`#596 <https://github.com/zscaler/zscaler-sdk-python/pull/596>`_) - Added ZPA `enrollment_certificates.get_enrolment_by_name(name)` to retrieve an enrollment certificate by exact (case-insensitive) name.

1.11.1 (October 6 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes
---------

(`#595 <https://github.com/zscaler/zscaler-sdk-python/pull/595>`_) - Fixed ZPA application segment add/update functions raising `TypeError` when `server_group_ids=None` is passed; `None` is now treated as not supplied. (`Issue #575 <https://github.com/zscaler/zscaler-sdk-python/issues/575>`_)

(`#595 <https://github.com/zscaler/zscaler-sdk-python/pull/595>`_) - Fixed ZPA `update_isolation_rule` and `update_isolation_rule_v2` raising `AttributeError` when `action` is omitted. (`Issue #574 <https://github.com/zscaler/zscaler-sdk-python/issues/574>`_)

(`#595 <https://github.com/zscaler/zscaler-sdk-python/pull/595>`_) - Fixed ZPA `update_app_protection_rule_v2` silently dropping `conditions` from the request. (`Issue #584 <https://github.com/zscaler/zscaler-sdk-python/issues/584>`_)

(`#595 <https://github.com/zscaler/zscaler-sdk-python/pull/595>`_) - ZPA policy `conditions` now accept lists as well as tuples (e.g. conditions loaded from JSON); list-shaped conditions were previously dropped. (`Issue #583 <https://github.com/zscaler/zscaler-sdk-python/issues/583>`_)

(`#595 <https://github.com/zscaler/zscaler-sdk-python/pull/595>`_) - Fixed ZPA policy error messages printing a literal `{err}` instead of the underlying error.

(`#595 <https://github.com/zscaler/zscaler-sdk-python/pull/595>`_) - Fixed ZPA `get_service_edge`, `delete_service_edge` and `bulk_delete_service_edges` to return the documented `(result, response, error)` tuple instead of a bare object or status code. Callers using the bare return value must now unpack the tuple. (`Issue #578 <https://github.com/zscaler/zscaler-sdk-python/issues/578>`_)

(`#595 <https://github.com/zscaler/zscaler-sdk-python/pull/595>`_) - Fixed ZPA `update_segment` failing whenever `clientless_app_ids` is passed; Browser Access apps are now matched by domain and segment ID. (`Issue #581 <https://github.com/zscaler/zscaler-sdk-python/issues/581>`_)

(`#595 <https://github.com/zscaler/zscaler-sdk-python/pull/595>`_) - Fixed ZIA `export_shadow_it_report` and `export_shadow_it_csv` sending an empty request body instead of the requested filters. Both now return the standard `(report, response, error)` tuple. (`Issue #594 <https://github.com/zscaler/zscaler-sdk-python/issues/594>`_)

Documentation
-------------

(`#595 <https://github.com/zscaler/zscaler-sdk-python/pull/595>`_) - Corrected the `enrollment_cert_id` description for ZPA `add_connector_group` and `add_service_edge_group`; the SDK does not look up the certificate automatically. (`Issue #565 <https://github.com/zscaler/zscaler-sdk-python/issues/565>`_)

(`#595 <https://github.com/zscaler/zscaler-sdk-python/pull/595>`_) - ZPA timeout rules: removed the ignored `action` argument from the v2 docstrings (the action is always `RE_AUTH`) and corrected the documented `reauth_timeout` / `reauth_idle_timeout` argument names. (`Issue #579 <https://github.com/zscaler/zscaler-sdk-python/issues/579>`_)

(`#595 <https://github.com/zscaler/zscaler-sdk-python/pull/595>`_) - Documented that ZPA application segment updates clear omitted port fields. (`Issue #580 <https://github.com/zscaler/zscaler-sdk-python/issues/580>`_)

(`#595 <https://github.com/zscaler/zscaler-sdk-python/pull/595>`_) - Documented the ZPA `204 No Content` update response behavior in the README. (`Issue #582 <https://github.com/zscaler/zscaler-sdk-python/issues/582>`_)

1.9.44 (September 1 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes
---------

(`#572 <https://github.com/zscaler/zscaler-sdk-python/pull/572>`_) - Fixed AI Guard policy detection requests not being dispatched through the legacy AI Guard client. `execute_policy` and `resolve_and_execute_policy` fell through to the standard OneAPI session and were sent without the AI Guard API key.

1.9.43 (August 18 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes
---------

* Updated docstrings and examples in ZPA app_connector_group and service_edge_group resources.


1.9.42 (August 18 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes
---------

(`#564 <https://github.com/zscaler/zscaler-sdk-python/pull/564>`_) - Fixed ZCC pagination so `has_next()`/`next()` properly traverse all pages on flat-array list endpoints (e.g. `list_devices`). (`Issue #563 <https://github.com/zscaler/zscaler-sdk-python/issues/563>`_)

1.9.41 (August 6 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements
-------------

(`#558 <https://github.com/zscaler/zscaler-sdk-python/pull/558>`_) - Added new ZPA Application Segment attributes:
  - `guestDetails`
  - `stickyEntity`
  - `stickyGroup`
  - `hbrEnabled`

(`#558 <https://github.com/zscaler/zscaler-sdk-python/pull/558>`_) - Added new ZIA URL Filtering and Cloud App Sdettings attributes:
  - `enableGoogleAIPrompt` - Indicates whether the use of generative AI prompts with Google AI by users should be categorized and logged
  - `enableQuillbotAIPrompt` - Indicates whether the use of generative AI prompts with QuillBot by users should be categorized and logged

1.9.40 (August 4 2026)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes
---------

(`#557 <https://github.com/zscaler/zscaler-sdk-python/pull/557>`_) - Added new ZIA URL Category function `list_categories_lite` to return lightweight key-value list of all or custom URL categories.
(`#557 <https://github.com/zscaler/zscaler-sdk-python/pull/557>`_) - Fixed ZCELL Model `sim_location_groups` to properly parse the `GeoFence` block attribute.

1.9.39 (July 27, 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements
-------------

Zscaler Internet Access (ZIA) New Endpoints

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - Added the following new ZIA Endpoints:

- Added ``GET /webDlpGlobalOptions`` Retrieves the DLP Advanced Settings information
- Added ``PUT /webDlpGlobalOptions`` Updates the existing DLP Advanced Settings.

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - Added the following new ZIA Endpoint DLP Applications endpoints:

- Added ``GET /endPointApplications`` Retrieves the list of endpoint applications.
- Added ``GET /endPointApplications/lite`` Retrieves a lightweight list of endpoint applications.
- Added ``GET /endPointApplications/count`` Retrieves the count of all endpoint applications.
- Added ``GET /endPointApplications/cloudApps/count`` Retrieves the count of well-known and discovered endpoint applications.
- Added ``GET /endPointApplications/policies`` Retrieves the list of policy rules associated with the specified endpoint applications.
- Added ``GET /endPointApplications/getCategoriesWithNonEmptyApps`` Retrieves the categories that currently have endpoint applications grouped within them.

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - Added the following new ZIA Endpoint DLP Custom Applications endpoints:

- Added ``GET /endPointApplications/customApps`` Retrieves the list of custom endpoint applications.
- Added ``GET /endPointApplications/customApp/{id}`` Retrieves the custom endpoint application based on the specified ID.
- Added ``POST /endPointApplications/customApp`` Adds a new custom endpoint application.
- Added ``PUT /endPointApplications/customApp/{id}`` Updates the custom endpoint application based on the specified ID.
- Added ``DELETE /endPointApplications/customApp/{id}`` Deletes the custom endpoint application based on the specified ID.

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - Added the following new ZIA Endpoint DLP Application Groups endpoints:

- Added ``GET /endPointApplicationGroups`` Retrieves the list of application tag groups.
- Added ``GET /endPointApplicationGroups/policies`` Retrieves the list of policy rules associated with the specified application tag groups.
- Added ``POST /endPointApplicationGroups`` Adds a new application tag group.
- Added ``PUT /endPointApplicationGroups/{id}`` Updates the application tag group based on the specified ID.
- Added ``PUT /endPointApplicationGroups/{id}/resources`` Updates the applications associated with the specified tag group.
- Added ``DELETE /endPointApplicationGroups/{id}`` Deletes the application tag group based on the specified ID.

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - Added the following new ZIA Endpoint DLP Resources endpoints:

- Added ``GET /dlpEndpointResource/{channel}`` Retrieves the list of DLP resources configured for the specified channel.
- Added ``GET /dlpEndpointResource/{channel}/{id}`` Retrieves the DLP resource based on the specified channel and ID.
- Added ``GET /dlpEndpointResource/{id}/groups`` Retrieves the list of tags to which the specified DLP resource is associated.
- Added ``POST /dlpEndpointResource`` Adds a new DLP endpoint resource.
- Added ``PUT /dlpEndpointResource/{id}`` Updates the DLP endpoint resource based on the specified ID.
- Added ``DELETE /dlpEndpointResource/{id}`` Deletes the DLP endpoint resource based on the specified ID.

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - Added the following new ZIA Endpoint DLP Resource Groups endpoints:

- Added ``GET /endPointDlpResourceGroups/{channel}`` Retrieves the list of DLP resource tags added for the specified channel.
- Added ``GET /endPointDlpResourceGroups/{id}/resources`` Retrieves the DLP resources associated with the specified tag group.
- Added ``PUT /endPointDlpResourceGroups/{id}/resources`` Updates the DLP resources associated with the specified tag group.
- Added ``POST /endPointDlpResourceGroups`` Adds a new DLP resource tag group.
- Added ``PUT /endPointDlpResourceGroups/{id}`` Updates the DLP resource tag group based on the specified ID.
- Added ``DELETE /endPointDlpResourceGroups/{id}`` Deletes the DLP resource tag group based on the specified ID.

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - Added the following new ZIA Endpoint DLP Rules endpoints:

- Added ``GET /endPointDlpRules`` Retrieves a list of Endpoint DLP rules.
- Added ``GET /endPointDlpRules/{id}`` Retrieves the Endpoint DLP rule based on the specified ID.
- Added ``GET /endPointDlpRules/fileTypeCategories`` Retrieves the file type categories supported by Endpoint DLP rules.
- Added ``POST /endPointDlpRules`` Adds a new Endpoint DLP rule.
- Added ``PUT /endPointDlpRules/{id}`` Updates the Endpoint DLP rule based on the specified ID.
- Added ``DELETE /endPointDlpRules/{id}`` Deletes the Endpoint DLP rule based on the specified ID.

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - Added the following new ZIA Endpoint DLP Exception (Sub) Rules endpoints:

- Added ``POST /endPointDlpRules/{id}/subRule`` Adds a new exception (sub) rule to an existing Endpoint DLP rule.
- Added ``PUT /endPointDlpRules/{id}/subRule/{subRuleId}`` Updates the Endpoint DLP exception (sub) rule based on the specified IDs.
- Added ``DELETE /endPointDlpRules/{id}/subRule/{subRuleId}`` Deletes the Endpoint DLP exception (sub) rule based on the specified IDs.

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - Added the following new ZIA Outbound Email DLP endpoint:

- Added ``GET /emailDlpRules/actions`` Retrieves the supported Outbound Email DLP rule actions for the specified email tenants as a CSV file.

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - Added the following new ZIA DNS Application Groups endpoints:

- Added ``GET /dnsApplicationGroups`` Retrieves a list of DNS application groups.
- Added ``GET /dnsApplicationGroups/{id}`` Retrieves the DNS application group based on the specified ID.
- Added ``POST /dnsApplicationGroups`` Adds a new DNS application group.
- Added ``PUT /dnsApplicationGroups/{id}`` Updates the DNS application group based on the specified ID.
- Added ``DELETE /dnsApplicationGroups/{id}`` Deletes the DNS application group based on the specified ID.

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - Added the following new ZIA End User Notification endpoints:

- Added ``GET /eunTemplate/{templateType}/product/{product}`` Retrieves the browser-based/ZCC end user notification template for the specified template type and product.
- Added ``GET /eunTemplate/{templateType}/featureEnablementStatus`` Retrieves the feature enablement status for the specified end user notification template type.
- Added ``GET /userConfirmation/product/{product}`` Retrieves the user confirmation template by policy for the specified product.
- Added ``GET /userConfirmation/globalDefaultTemplates`` Retrieves the global default user confirmation templates.
- Added ``GET /userConfirmation/{templateType}/featureEnablementStatus`` Retrieves the notification enablement feature status for the specified template type.

Zscaler Private Access (ZPA) New Endpoints

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - Added the following new ZPA Policy Group Controller Endpoints:

- Added ``GET /policyGroupSet/{groupSetId}/group/{groupId}`` Get a specific Policy Group by ID within a Policy Group Set
- Added ``PUT /policyGroupSet/{groupSetId}/group/{groupId}`` Update an existing Policy Group.
- Added ``DELETE /policyGroupSet/{groupSetId}/group/{groupId}`` Delete an existing Policy Group.
- Added ``POST /policyGroupSet/{groupSetId}/group/search`` Get All Policy Groups within a Policy Group Set with advanced search and pagination.
- Added ``POST /policyGroupSet/{groupSetId}/group/{groupId}/reorder/{newOrder}`` Update an existing Policy Group Order.
- Added ``GET /policyGroupSet/{groupSetId}/group/all`` Get All Policy Groups within a Policy Group Set.
- Added ``GET /policyGroupSet/{groupSetId}/group`` Add a new Policy Group to a Policy Group Set.

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - Added the following new ZPA Policy Group Rule Controller Endpoints:

- Added ``GET /policyGroupSet/{groupSetId}/group/{groupId}/rule/{ruleId}`` Get a policy rule within a policy group
- Added ``DELETE /policyGroupSet/{groupSetId}/group/{groupId}/rule/{ruleId}`` Delete a policy rule within a policy group
- Added ``GET /policyGroupSet/{groupSetId}/group/{groupId}/rule`` Get All Policy Groups Rules within a Policy Group with advanced search and pagination.
- Added ``POST /policyGroupSet/{groupSetId}/group/{groupId}/rule`` Add a new policy rule for a given policy group.
- Added ``PUT /policyGroupSet/{groupSetId}/group/{groupId}/rule/{ruleId}/reorder/{newOrder}`` Update rule order of a rule within policy group

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - Added the following new ZPA Policy Group Set Controller Endpoints:

- Added ``GET /policyGroupSet/{groupSetId}`` Get a specific Policy Group Set by ID.
- Added ``GET /policyGroupSet`` Get all Policy Group Sets for a customer.
- Added ``GET /policyGroupSet/policyType/{policyType}/rules`` Get paginated rules across groups within a Policy Group Set.
- Added ``GET /policyGroupSet/policyType/{policyType}/summary`` Get Policy Group Set Summary fo a customer for policy type.
- Added ``GET /policyGroupSet/policyType/{policyType}`` Get Policy Group Set fo a customer for policy type.
- Added ``GET /policyGroupSet/policyType/{policyType}/summaryStats`` Get summary stats for groups and rules within a Policy Group Set.

Zscaler AI Guard (AIGuard) New Service and Endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#549 <https://github.com/zscaler/zscaler-sdk-python/pull/549>`_) - Added full OneAPI support for the Zscaler AI Guard (`aiguard`) service. AI Guard resources are now accessible via ``client.aiguard``. All AI Guard configuration resources are supported through the OneAPI client (Zidentity); the policy detection endpoints (``/v1/detection/*``) are not exposed through OneAPI and remain available via ``LegacyAIGuardClient``. New resources: Detection Policies, Policy Match Rules, LLM Providers (including provider types), LLM Provider Credentials, LLM Applications, and LLM Application Credentials (including credential regeneration and referential checks).

(`#554 <https://github.com/zscaler/zscaler-sdk-python/pull/554>`_) - The following new AI Guard API endpoints were added:

- Added ``GET /detections/policies`` to retrieve the list of detection policies.
- Added ``GET /detections/policies/{policyId}`` to retrieve a detection policy by ID.
- Added ``GET /detections/policies/name/{name}`` to retrieve a detection policy by name.
- Added ``POST /detections/policies`` to create a new detection policy.
- Added ``PUT /detections/policies/{policyId}`` to update a detection policy.
- Added ``DELETE /detections/policies/{policyId}`` to delete a detection policy.
- Added ``GET /detections/policy-match-rules`` to retrieve the list of policy match rules.
- Added ``GET /detections/policy-match-rules/{ruleId}`` to retrieve a policy match rule by ID.
- Added ``GET /detections/policy-match-rules/name/{name}`` to retrieve a policy match rule by name.
- Added ``POST /detections/policy-match-rules`` to create a new policy match rule.
- Added ``PUT /detections/policy-match-rules/{ruleId}`` to update a policy match rule.
- Added ``DELETE /detections/policy-match-rules/{ruleId}`` to delete a policy match rule.
- Added ``GET /llm-providers`` to retrieve the list of LLM providers.
- Added ``GET /llm-providers/{providerId}`` to retrieve an LLM provider by ID.
- Added ``GET /llm-providers/name/{name}`` to retrieve an LLM provider by name.
- Added ``GET /llm-providers/{providerId}/referential-check`` to retrieve resources referencing an LLM provider.
- Added ``GET /llm-provider-types`` to retrieve the list of supported LLM provider types.
- Added ``GET /llm-provider-types/{type}`` to retrieve a specific LLM provider type.
- Added ``POST /llm-providers`` to create a new LLM provider.
- Added ``PUT /llm-providers/{providerId}`` to update an LLM provider.
- Added ``DELETE /llm-providers/{providerId}`` to delete an LLM provider.
- Added ``GET /llm-provider-credentials`` to retrieve the list of LLM provider credentials.
- Added ``GET /llm-provider-credentials/{credentialId}`` to retrieve an LLM provider credential by ID.
- Added ``GET /llm-provider-credentials/name/{name}`` to retrieve an LLM provider credential by name.
- Added ``GET /llm-provider-credentials/{credentialId}/referential-check`` to retrieve resources referencing an LLM provider credential.
- Added ``POST /llm-provider-credentials`` to create a new LLM provider credential.
- Added ``PUT /llm-provider-credentials/{credentialId}`` to update an LLM provider credential.
- Added ``DELETE /llm-provider-credentials/{credentialId}`` to delete an LLM provider credential.
- Added ``GET /llm-applications`` to retrieve the list of LLM applications.
- Added ``GET /llm-applications/{applicationId}`` to retrieve an LLM application by ID.
- Added ``GET /llm-applications/name/{name}`` to retrieve an LLM application by name.
- Added ``GET /llm-applications/{applicationId}/referential-check`` to retrieve resources referencing an LLM application.
- Added ``POST /llm-applications`` to create a new LLM application.
- Added ``PUT /llm-applications/{applicationId}`` to update an LLM application.
- Added ``DELETE /llm-applications/{applicationId}`` to delete an LLM application.
- Added ``GET /llm-application-credentials`` to retrieve the list of LLM application credentials.
- Added ``GET /llm-application-credentials/{credentialId}`` to retrieve an LLM application credential by ID.
- Added ``GET /llm-application-credentials/name/{name}`` to retrieve an LLM application credential by name.
- Added ``GET /llm-application-credentials/{credentialId}/referential-check`` to retrieve resources referencing an LLM application credential.
- Added ``POST /llm-application-credentials`` to create a new LLM application credential.
- Added ``POST /llm-application-credentials/{credentialId}/regenerate`` to regenerate an LLM application credential.
- Added ``PUT /llm-application-credentials/{credentialId}`` to update an LLM application credential.
- Added ``DELETE /llm-application-credentials/{credentialId}`` to delete an LLM application credential.

Zscaler AI Guard (AIGuard) Policy Detection via Legacy Client
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#549 <https://github.com/zscaler/zscaler-sdk-python/pull/549>`_) - The AI Guard policy detection endpoints (``POST /v1/detection/execute-policy`` and ``POST /v1/detection/resolve-and-execute-policy``) are not exposed through OneAPI and are served by the AI Guard legacy client, ``LegacyAIGuardClient``. They are reached via ``client.aiguard.policy_detection`` and authenticate with an AI Guard API key (``api_key`` / ``AIGUARD_API_KEY``) against ``https://api.<cloud>.zseclipse.net``. All other AI Guard resources remain OneAPI only via ``ZscalerClient``.

.. code-block:: python

    from zscaler.oneapi_client import LegacyAIGuardClient

    with LegacyAIGuardClient({"api_key": "<api key>", "cloud": "us1"}) as client:
        result, _, err = client.aiguard.policy_detection.resolve_and_execute_policy(
            content="User prompt or AI response to scan",
            direction="IN",
        )

Deprecations
-------------

(`#549 <https://github.com/zscaler/zscaler-sdk-python/pull/549>`_) - AI Guard configuration resources are supported via the OneAPI client. The AI Guard legacy client is retained as ``LegacyAIGuardClient`` solely for policy detection (``client.aiguard.policy_detection``), because ``/v1/detection/execute-policy`` and ``/v1/detection/resolve-and-execute-policy`` are not exposed through OneAPI. The ``client.zguard`` property remains as a deprecated alias for ``client.aiguard``.

1.9.38 (July 14, 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes
---------

(`#548 <https://github.com/zscaler/zscaler-sdk-python/pull/548>`_) - Fixed ZPA `application_segment` model to include new attributes `extDomain`, `extDomainName`, 


1.9.37 (July 8, 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes
---------

(`#544 <https://github.com/zscaler/zscaler-sdk-python/pull/544>`_) - Added newly nested attributes within the ZPA `app_connectors` and `app_connector_groups` models.


1.9.36 (July 7, 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes
---------

(`#543 <https://github.com/zscaler/zscaler-sdk-python/pull/543>`_) - Fixed ZCELL Sim Handling model details.

1.9.35 (July 6, 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements
-------------

Zscaler Cellular (ZCell) New Endpoints

(`#542 <https://github.com/zscaler/zscaler-sdk-python/pull/542>`_) - Added the following new Zscaler Cellular (ZCell) API Endpoints:

- Added ``GET /customers/{id}/anomaly-policy`` to retrieve the list of anomaly policies.
- Added ``POST /customers/{id}/anomaly-policy`` to create a new anomaly policy.
- Added ``PATCH /customers/{id}/anomaly-policy/{policyId}`` to update an anomaly policy.
- Added ``DELETE /customers/{id}/anomaly-policy/{policyId}`` to delete an anomaly policy.
- Added ``GET /customers/{id}/anomaly-policy/{policyId}/logs`` to retrieve past anomaly policy logs.
- Added ``PATCH /customers/{id}/anomaly-policy/{policyId}/status`` to enable or disable an anomaly policy.
- Added ``GET /customers/{id}/anomaly-policy/{policyId}/violations`` to retrieve anomaly policy violations.
- Added ``GET /customers/{id}/anomaly-policy/{policyId}/violations/{iccid}`` to retrieve anomaly policy violations by ICCID.
- Added ``GET /customers/{id}/sim-location-groups`` to retrieve the list of SIM location groups.
- Added ``GET /customers/{id}/sim-location-groups/{groupId}`` to retrieve a SIM location group.
- Added ``POST /customers/{id}/sim-location-groups`` to create a SIM location group.
- Added ``PUT /customers/{id}/sim-location-groups/{groupId}`` to update a SIM location group.
- Added ``DELETE /customers/{id}/sim-location-groups/{groupId}`` to delete a SIM location group.
- Added ``POST /customers/{id}/sim/analytics/map`` to retrieve SIM analytics map data.
- Added ``GET /customers/{id}/sim/analytics/summary`` to retrieve the SIM analytics summary.
- Added ``GET /customers/{id}/sim/analytics/usage/countries`` to retrieve SIM usage by country.
- Added ``GET /customers/{id}/sim/analytics/usage/day`` to retrieve SIM usage by day.
- Added ``GET /customers/{id}/sim/analytics/usage/sims`` to retrieve SIM usage by SIM.
- Added ``GET /customers/{id}/regions`` to retrieve the list of customer regions.
- Added ``PUT /customers/{id}/regions`` to deploy or update customer regions.
- Added ``GET /customers/{id}/regions/operational-status`` to retrieve the operational status of customer regions.
- Added ``POST /audit/customers/{id}/search`` to search customer audit data.
- Added ``GET /audit/metadata`` to retrieve audit metadata.
- Added ``POST /network-events/{id}/search/startTime/{startTime}/endTime/{endTime}`` to search network events within a time window.
- Added ``GET /customers/{id}/sims/details`` to retrieve SIM details by ICCID.
- Added ``POST /customers/{id}/sims/download`` to download SIM data as a CSV file.
- Added ``PATCH /customers/{id}/sims/assign/tag`` to assign a tag to SIMs.
- Added ``PATCH /customers/{id}/sims/lock`` to lock SIMs.
- Added ``POST /customers/{id}/sims/search`` to search SIM data with filtering and pagination.
- Added ``PATCH /customers/{id}/sims/status`` to update the status of SIMs.
- Added ``PATCH /customers/{id}/sims/{iccid}/assign`` to assign an eSIM and return the activation code.
- Added ``PATCH /customers/{id}/sims/{iccid}/state`` to fetch and refresh the provider eSIM state.
- Added ``GET /customers/{id}/tag`` to retrieve the list of tags.
- Added ``POST /customers/{id}/tag`` to create a new tag.
- Added ``GET /customers/{id}`` to retrieve customer data.
- Added ``PUT /customers/{id}`` to activate an end customer.
- Added support for a configurable ZCell customer id via the ``zcellCustomerId`` config attribute and the ``ZCELL_CUSTOMER_ID`` environment variable, which is automatically injected into the ``/customers/{id}`` request path so it does not need to be passed on every call. The explicit ``id`` argument is still supported and takes precedence. This value is independent from ZPA's ``customerId``.

Zscaler Private Access (ZPA) New Endpoints

(`#542 <https://github.com/zscaler/zscaler-sdk-python/pull/542>`_) - Added the following new Zscaler Private Access (ZPA) API Endpoints:

- Added ``GET /application/host/{host_id}`` - Get federated applications with search, sorting, and pagination
- Added ``PUT /application/federate`` - Federate an application with guest customers
- Added ``PUT /policySet/rules/policyType/GLOBAL_POLICY/guest/{guest_id}`` - Get policy rules created by partner on federated applications
- Added ``GET /businessContinuitySettings/certificate`` - Download SP Certificate
- Added ``GET /businessContinuitySettings/metadata`` - Download SP Metadata information
- Added ``GET /businessContinuitySettings`` - Gets Business Continuity Setting for customer
- Added ``POST /businessContinuitySettings`` - Creates Business Continuity Setting for the customer
- Added ``GET /businessContinuitySettings/{id}`` - Get Business Continuity Setting for the given customer by Id
- Added ``PUT /businessContinuitySettings/{id}`` - Update Business Continuity Setting for the given customer by Id
- Added ``DELETE /businessContinuitySettings/{id}`` - Delete Business Continuity Setting for the Customer
- Added ``GET /iamidpmapping`` Retrieves the IamIdpMapping details for the customer
- Added ``GET /privateCloud`` Retrieves all configured Private clouds for the specified customer.
- Added ``GET /privateCloud`` Retrieves Private cloud details for the specified ID.
- Added ``POST /privateCloud`` Adds a new Private cloud for the specified customer.
- Added ``PUT /privateCloud`` Updates the Private cloud for the specified ID.
- Added ``DELETE /privateCloud`` Deletes the Private cloud for the specified ID.
- Added ``GET /tenant-federation/partners`` Retrieves active federation partners for a customer.
- Added ``PUT /tenant-federation/approval`` Request approval for tenant federation using token.
- Added ``POST /tenant-federation/token`` Create federation token for a customer by microtenant.
- Added ``POST /tenant-federation/token/verify`` Verify federation token.
- Added ``GET /tenant-federation`` Get provisioning requests for a customer with search, sorting, and pagination.
- Added ``DELETE /tenant-federation/{federation_id}`` Delete tenant federation by Federation ID.
- Added ``PUT /tenant-federation/{federation_id}/provisioning-state/{status}`` Update tenant federation provisioning state (APPROVED, DENIED, TERMINATED).
- Added ``PUT /tenant-federation/{federation_id}/notes`` Update notes for tenant federation provisioning. Initiator updates initiatorNotes, partner updates partnerNotes.
- Added ``PUT /tenant-federation/{federation_id}/federatopm-state/{status}`` Update tenant federation status (ACTIVE or INACTIVE).

Zscaler Internet Access (ZIA) New Endpoints

(`#542 <https://github.com/zscaler/zscaler-sdk-python/pull/542>`_) - Added the following new Zscaler Internet Access (ZIA) API Endpoints:

- Added ``GET /integrationPartners`` Retrieves a list of partners and services integrated with the Zscaler service
- Added ``GET /integrationPartners/crowdStrike/endpoints`` Retrieves the list of CrowdStrike endpoints based on the indicator of compromise (IOC) query, with pagination support
- Added ``POST /integrationPartners/crowdStrike/endpoints`` Accepts a list of CrowdStrike endpoint or device IDs in the request body and fetches detailed endpoint or device data for those IDs
- Added ``GET /integrationPartners/crowdStrike/whitelistedBaseUrls`` Retrieves a list of CrowdStrike configured whitelisted base URLs (allowist URLs).
- Added ``POST /integrationPartners/microsoftDefender/endpoints`` Configures the integration of Microsoft Defender for Endpoint APIs with Zscaler.
- Added ``GET /integrationPartners/sandbox/report/{md5}`` Retrieves the MD5 hash of the file required to view the Sandbox Detail Report.
- Added ``GET /httpHeaderProfile`` Retrieves a list of HTTP header profiles.
- Added ``POST /httpHeaderProfile`` Adds a new HTTP header profile.
- Added ``PUT /httpHeaderProfile/{id}`` Updates the HTTP header profile based on the specified ID
- Added ``DELETE /httpHeaderProfile/{id}`` Deletes the HTTP header profile based on the specified ID
- Added ``GET /httpHeaderActionProfile`` Retrieves a list of HTTP header insertion profiles.
- Added ``POST /httpHeaderActionProfile`` Adds a new HTTP header insertion profile.
- Added ``PUT /httpHeaderActionProfile/{id}`` Updates the HTTP header insertion profile based on the specified ID
- Added ``DELETE /httpHeaderActionProfile/{id}`` Deletes the HTTP header insertion profile based on the specified ID


1.9.34 (July 1, 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes
---------

* (`#539 <https://github.com/zscaler/zscaler-sdk-python/pull/539>`_) - Fixed ZPA `pra_approval` attribute `working_hours`.


1.9.33 (June 23, 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes
---------

* (`#535 <https://github.com/zscaler/zscaler-sdk-python/pull/535>`_) - Fixed OneAPI (Zidentity US) support for the government (FedRAMP) clouds.

1.9.32 (June 23, 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements
-------------

* (`Issue #526 <https://github.com/zscaler/zscaler-sdk-python/issues/526>`_) - Added OneAPI (Zidentity) support for the government (FedRAMP) clouds. Setting ``cloud=gov`` or ``cloud=govus`` on ``ZscalerClient`` now routes OAuth to the correct Zidentity identity provider (``https://{vanityDomain}.zidentitygov.net`` / ``https://{vanityDomain}.zidentitygov.us``) and API calls to the correct gateway (``https://api.zscalergov.net`` / ``https://api.zscalergov.us``). Previously these clouds produced non-resolvable hostnames and failed on every call.

Bug Fixes
---------

* (`#534 <https://github.com/zscaler/zscaler-sdk-python/pull/534>`_) - Fixed ZPA ``add_timeout_rule`` (v1) so ``re_auth_timeout``/``re_auth_idle_timeout`` serialize to the API's ``reauthTimeout``/``reauthIdleTimeout`` keys instead of the rejected ``reAuth*`` form.


1.9.31 (May 29, 2026)
---------------------------

Notes
-------

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements
-------------

* (`#525 <https://github.com/zscaler/zscaler-sdk-python/pull/525>`_) - Added the following new ZIA Email Profile endpoints
  - `GET /emailRecipientProfile` Retrieves a list of email profiles.
  - `POST /emailRecipientProfile` Add email profiles.
  - `GET /emailRecipientProfile/{id}` Retrieve individual email profiles.
  - `PUT /emailRecipientProfile/{id}` Update individual email profiles.
  - `DELETE /emailRecipientProfile/{id}` Delete individual email profiles.

Bug Fixes:
------------

* (`#525 <https://github.com/zscaler/zscaler-sdk-python/pull/525>`_) - Fixed ZPA `application_segment` model class `AppResource` to parse the list attribute `inconsistentConfigDetails`

`* (`#525 <https://github.com/zscaler/zscaler-sdk-python/pull/525>`_)` - Fixed resource registration `app_connectors` within the Legacy ZPA Client.

* (`Issue #526 <https://github.com/zscaler/zscaler-sdk-python/issues/526>`_) - Added OneAPI (Zidentity) support for the government (FedRAMP) clouds. Setting ``cloud=gov`` or ``cloud=govus`` on ``ZscalerClient`` now routes OAuth to the correct Zidentity identity provider (``https://{vanityDomain}.zidentitygov.net`` / ``https://{vanityDomain}.zidentitygov.us``) and API calls to the correct gateway (``https://api.zscalergov.net`` / ``https://api.zscalergov.us``). Previously these clouds produced non-resolvable hostnames and failed on every call.

1.9.30 (May 21, 2026)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes:
------------

* (`#517 <https://github.com/zscaler/zscaler-sdk-python/pull/517>`_) - Addressed `Issue #514 <https://github.com/zscaler/zscaler-sdk-python/issues/514>`_: ``lss.update_lss_config()`` now builds the PUT body from caller-supplied fields only — omitting ``source_log_type`` no longer raises ``KeyError``, and ``enabled``/``use_tls`` default to ``None`` instead of force-toggling the resource on every update. The update also fixes the earlier ``policy.invalid.mapping.input`` failure by including ``config.id`` in the body and dynamically resolving ``policyRuleResource.policySetId`` from the ``SIEM_POLICY`` policy type when ``policy_rules`` is provided.

Enhancements
-------------

* (`#517 <https://github.com/zscaler/zscaler-sdk-python/pull/517>`_) - Added the following new ZIA Secure Browsing V2 Endpoints
  - `GET browserControlSettings/supportedBrowserVersions` Retrieves a list of all supported browsers and their versions.
  - `PUT browserControlSettings/smartIsolation` Updates the Smart Browser Isolation policy settings.
  - `GET browserControlSettings` Retrieves the Browser Control status and the list of configured browsers in the Browser Control policy
  - `PUT browserControlSettings` Updates the Browser Control settings.

1.9.29 (May 15, 2026)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements
--------------

* (`#513 <https://github.com/zscaler/zscaler-sdk-python/pull/513>`_) - Added the following new ZIA Custom IPS Signature Rules endpoints
  - ``GET /ipsSignatureRules`` Retrieves a list of custom IPS signature rules.
  - ``POST /ipsSignatureRules`` Adds a new custom IPS signature rule.
  - ``GET /ipsSignatureRules/{id}`` Retrieves the custom IPS signature rules based on the specified ID
  - ``DELETE /ipsSignatureRules/{id}`` Deletes the custom IPS signature rules based on the specified ID
  - ``PUT /ipsSignatureRules/{id}`` Updates the custom IPS signature rules based on the specified ID
  - ``POST /ipsSignatureRules/validateRuleText`` Validates a new custom signature rule based on specific predefined conditions, such as syntax errors, duplicate signatures, and more
  - ``POST /ipsSignatureRules/export`` Exports the custom IPS signature rules to a CSV file

1.9.28 (May 12, 2026)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes:
------------

* (`#510 <https://github.com/zscaler/zscaler-sdk-python/pull/510>`_) - Addressed `Issue #506 <https://github.com/zscaler/zscaler-sdk-python/issues/506>`_: ``server_groups.update_group()`` now strips the ``applications`` collection from the GET-derived PUT body unless the caller explicitly passes ``applications=[...]``. The field is not required to update connector-group / server membership, and round-tripping it could exceed the API's payload-size cap on tenants whose server group is associated with a large number of application segments. This is a defensive client-side workaround; the underlying API-level 1,000-application-segments-per-server-group limit still applies.

1.9.27 (May 1, 2026)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes:
------------

* ZPA-#507 unify ID-list helper and preserve string IDs on the wire

1.9.26 (May 1, 2026)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes:
------------

* (`#502 <https://github.com/zscaler/zscaler-sdk-python/pull/502>`_) - Fixed ZCC Forwarding Profile and App Profile models and functions

* (`#507 <https://github.com/zscaler/zscaler-sdk-python/pull/507>`_) - Extended ``zscaler/utils.py`` ``transform_common_id_fields`` with a ``coerce_ids: bool = True`` keyword. When ``True`` (default) numeric-looking string IDs are still coerced to ``int`` to satisfy ZIA/ZTW APIs; when ``False`` IDs pass through verbatim. This protects ZPA's 19-digit string IDs (e.g. ``"216196257331405454"``) from being silently retyped to ``int`` on the wire — the API accepts both, but the canonical shape is string and downstream JS clients lose precision on numbers > 2^53. All 24 existing ZIA/ZTW call sites are unchanged.

* (`#507 <https://github.com/zscaler/zscaler-sdk-python/pull/507>`_) - Migrated 8 ZPA service files (18 call sites) from ``add_id_groups`` to ``transform_common_id_fields(self.reformat_params, kwargs, body, coerce_ids=False)`` so all ZPA ID-list reformatting flows through a single helper while preserving string IDs on the wire: ``application_segment.py`` (2 sites), ``app_segments_pra.py`` (2), ``app_segments_inspection.py`` (2), ``app_segments_ba.py`` (2), ``app_segments_ba_v2.py`` (2), ``user_portal_link.py`` (2), ``server_groups.py`` (2), and ``policies.py`` (4). Behaviour is identical today (existing manual ``body[wireKey] = [{"id": x} for x in body.pop(snake_key)]`` blocks still pre-empt the helper for the explicitly-handled fields), but the helper is now safe to lean on for new ID kwargs without a coercion regression.

* (`#507 <https://github.com/zscaler/zscaler-sdk-python/pull/507>`_) - Added ``tests/unit/test_utils.py`` with 12 unit tests pinning both modes of ``transform_common_id_fields`` — the ZIA/ZTW int-coercion default (list-of-str/int/dict, snake-to-wire remap, missing-key no-op, single-dict coercion) and the ZPA ``coerce_ids=False`` string-preservation path including a regression guard that fails if a 19-digit string ID is ever silently retyped, plus a sanity check that the default keyword still equals ``coerce_ids=True``.

1.9.25 (April 30, 2026)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes:
------------

* (`#501 <https://github.com/zscaler/zscaler-sdk-python/pull/501>`_) - Introduced a new model-driven serializer for the ZCC service (``zscaler/zcc/_field_introspect.py`` + ``zscaler/zcc/_serialize.py``) that converts ``snake_case`` user input into the exact wire casing declared by each ``ZscalerObject`` subclass's ``request_format()`` (e.g. ``enforceSplitDNS``, ``oneIdMTDeviceAuthEnabled``). The serializer is wired into ``web_policy_edit`` via a ``_ZccWireBody`` marker that ``RequestExecutor._prepare_body()`` passes through unchanged, so the existing ``FIELD_EXCEPTIONS`` workaround in ``zscaler/helpers.py`` is no longer the only line of defence against ZCC's inconsistent attribute casing.

* (`#501 <https://github.com/zscaler/zscaler-sdk-python/pull/501>`_) - Fixed `Issue #458 <https://github.com/zscaler/zscaler-sdk-python/issues/458>`_: ``web_policy_edit`` was returning ``400 Bad Request — type mismatch`` on ``policyExtension.zccFailCloseSettingsExitUninstallPassword`` (and three sibling ``lockdownOn*`` fields). ``PolicyExtension.__init__`` had four malformed multi-line conditional assignments that bound the entire ``policyExtension`` dict to scalar string attributes; the conditionals are now correctly parenthesised so each field receives only its own value.

* (`#501 <https://github.com/zscaler/zscaler-sdk-python/pull/501>`_) - Fixed `Issue #500 <https://github.com/zscaler/zscaler-sdk-python/issues/500>`_: ``LegacyZCCClient`` hardcoded the ``api-mobile.zscaler.net`` subdomain, which broke tenants on ``zscalerten`` (which require ``mobile6.zscaler.net``). ``zscaler/zcc/legacy.py`` now derives the host dynamically from the ``cloud`` value via ``_build_zcc_base_url()`` and a new ``_ZCC_CLOUD_SUBDOMAIN_OVERRIDES`` map (default ``api-mobile``; ``zscalerten`` → ``mobile6``); both the base URL and the OAuth login URL honour the override automatically.

* (`#501 <https://github.com/zscaler/zscaler-sdk-python/pull/501>`_) - Reworked ``web_policy_edit`` to reflect the ZCC API's request/response asymmetry: requests carry flat ``groupIds: list[int]`` / ``userIds: list[str]`` lists, while responses return nested ``groups`` / ``users`` objects. The legacy ``transform_common_id_fields(reformat_params, ...)`` call was removed and the docstring now documents both shapes (and includes ``Keyword Args`` coverage for every ``WebPolicy`` attribute and its 10 nested model classes).

* (`#501 <https://github.com/zscaler/zscaler-sdk-python/pull/501>`_) - Fixed ``TypeError: 'int' object is not iterable`` in ``zscaler/utils.py`` ``zcc_param_mapper`` when ``device_type`` was passed as a single integer (e.g. ``device_type=3``). The scalar-to-list normalisation now wraps both ``str`` and ``int`` inputs before iterating.

* (`#501 <https://github.com/zscaler/zscaler-sdk-python/pull/501>`_) - Refactored ZCC integration tests (``test_application_profiles.py``, ``test_custom_ip_base_apps.py``, ``test_predefined_ip_based_apps.py``, ``test_process_based_apps.py``, ``test_web_policy.py``) to the standard single-method ``try / except / finally`` lifecycle pattern. ``test_web_policy.py`` adds a self-healing pre-cleanup phase (the ``/web/policy/edit`` create endpoint silently rejects duplicate names with ``success=false, id=0``) and asserts only the API's actual contract — ``success == "true"`` and a non-zero ``id`` parsed eagerly from the raw response body so the ``finally`` cleanup is always reachable.

* (`#501 <https://github.com/zscaler/zscaler-sdk-python/pull/501>`_) - Added a unit-test suite (``tests/unit/zcc/test_zcc_serialize.py``) covering field-map introspection, nested-class detection, round-trip parity against the real ZCC web-policy payloads (``android``/``ios``/``linux``/``mac``/``windows``), idempotence of ``zcc_to_wire``, and a regression guard that surfaces top-level keys present in payloads but not yet declared by the SDK model.

1.9.24 (April 28, 2026)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes:
------------

* (`#499 <https://github.com/zscaler/zscaler-sdk-python/pull/499>`_) - Fixed ``TypeError`` in ``zia.pac_files.add_pac_file()`` and ``clone_pac_file()`` caused by an incorrect ``body=`` keyword passed to the internal ``validate_pac_file()`` call (now uses ``pac_file_content=``). Resolves `Issue #497 <https://github.com/zscaler/zscaler-sdk-python/issues/497>`_.


1.9.23 (April 27, 2025) - 🧪 Zscaler Python SDK v2.x — Public Preview / Beta
----------------------------------------------------------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements
--------------

* (`#496 <https://github.com/zscaler/zscaler-sdk-python/pull/493>`_)

  A new **data-driven** Python SDK — generated from the official Zscaler
  OpenAPI specifications — is now available as a pre-release (``2.0.0bN``)
  on PyPI.

  .. code-block:: bash

     pip install --pre --upgrade "zscaler-sdk-python>=2.0.0b1"

  **Please read before adopting v2.x:**

  - **OneAPI only.** Legacy per-product authentication
    (``LegacyZIAClient``, ``LegacyZPAClient``, etc.) is **not** supported
    and will **not** be added. Your tenant must be on
    `Zidentity <https://help.zscaler.com/zidentity/what-zidentity>`_.
  - **Limited product coverage in the beta:** ZIA, ZDX, ZIdentity. ZPA,
    ZCC, ZTW, ZTB, and ZWA remain on v1.x for now.
  - **Breaking changes.** Migrating from v1.x will require code
    changes — import paths, method signatures, models, and error
    classes all change.
  - **v1.x remains the recommended GA release** and continues to
    receive bug fixes and security patches.

  📖 Full v2.x docs:
  `Zscaler Automation Hub – Python SDK
  <https://automate.zscaler.com/docs/tools/sdk-documentation/sdk-getting-started>`_

  🔁 v1.x → v2.x migration guide:
  `UPGRADE_GUIDE.md
  <https://github.com/zscaler/zscaler-sdk-python/blob/master/UPGRADE_GUIDE.md>`_

1.9.22 (April 23, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes:
------------

* (`#493 <https://github.com/zscaler/zscaler-sdk-python/pull/493>`_) - Added a dedicated ``NetworkServicesLite`` model (with a nested ``NetworkServiceExtensions`` block) for the ZIA ``/networkServices/lite`` endpoint, exposing the ``extensions.tag`` payload returned by the API. ``list_network_services_lite()`` now hydrates this richer model.

* (`#493 <https://github.com/zscaler/zscaler-sdk-python/pull/493>`_) - Fixed `Issue #492 <https://github.com/zscaler/zscaler-sdk-python/issues/492>`_: camelCase response keys with digit/letter boundaries (e.g. ``isNameL10nTag``, ``ipV6Enabled``) were silently corrupted by ``APIClient.form_response_body()`` because ``pydash.strings.camel_case`` re-tokenized them (turning ``L10n`` into ``L10N``), causing model fields to resolve to ``None``. The normalizer now uses the SDK's own ``to_lower_camel_case`` helper, which preserves already-camelCase keys verbatim and consults ``FIELD_EXCEPTIONS`` for snake_case input. The fix is applied centrally and benefits every OneAPI endpoint.

1.9.21 (April 14, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements
--------------

* (`#484 <https://github.com/zscaler/zscaler-sdk-python/pull/484>`_) - Migrated ZIdentity (zid) service to the new ``/ziam/admin/api/v1`` URL path:
  * Updated ``request_executor.py`` base URL resolution to use ``/ziam/`` prefix instead of the legacy ``/zidentity`` and ``/admin/api/v1`` patterns
  * Service type for ZIdentity endpoints is now ``ziam`` (previously ``zidentity``)
  * Base URL no longer includes ``/admin/api/v1``; the full path is carried by the endpoint, preventing URL duplication
  * Added snake_case body preservation for ``/ziam/`` endpoints in ``_prepare_body()``
  * Updated ``oneapi_response.py`` pagination and response parsing to use ``ziam`` service type
  * Package name remains ``zid``; ``client.zid`` and ``client.zidentity`` accessors unchanged

1.9.20 (March 30, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements
--------------

* (`#478 <https://github.com/zscaler/zscaler-sdk-python/pull/478>`_) - Added JMESPath client-side filtering support via ``resp.search(expression)`` on all ``list_`` response objects for filtering and projection of API results without additional API calls.

Bug Fixes:
------------

* (`#478 <https://github.com/zscaler/zscaler-sdk-python/pull/478>`_) - Fixed ZIA pagination where ``has_next()`` returned ``False`` after the first page for flat-list endpoints. Normalized ``SERVICE_PAGE_LIMITS`` keys and ``pageSize`` parameter resolution to correctly drive page-based iteration.

1.9.19 (March 27, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes:
------------

* (`#476 <https://github.com/zscaler/zscaler-sdk-python/pull/476>`_) - Fixed ZPA Service Edge Controller attribute incosistency.

1.9.18 (March 26, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.10, v3.11, v3.12**

Enhancements
--------------

* (`#474 <https://github.com/zscaler/zscaler-sdk-python/pull/474>`_) - Added new ZMS (Zscaler Microsegmentation) GraphQL service:
  * ``agents`` - List agents, agent connection status statistics, agent version statistics
  * ``agent_groups`` - List agent groups, get agent group TOTP secrets
  * ``nonces`` - List nonces (provisioning keys), get nonce by ID
  * ``resources`` - List resources, resource protection status, event metadata
  * ``resource_groups`` - List resource groups, get members, protection status
  * ``policy_rules`` - List policy rules, list default policy rules
  * ``app_zones`` - List app zones with filtering and pagination
  * ``app_catalog`` - List app catalog entries with filtering and ordering
  * ``tags`` - List tag namespaces, tag keys, and tag values
  * Access via ``client.zms`` or ``client.zmicroseg`` (OneAPI authentication only)
  * Includes 35 enums, 17 input filter types, and 9 common response models
  * Centralized GraphQL error handling via ``response_checker.py``
  * VCR integration tests, unit tests, Sphinx documentation, and CI workflow

* (`#474 <https://github.com/zscaler/zscaler-sdk-python/pull/474>`_)  - Renamed ``zinsights`` package to ``zins``:
  * Package ``zscaler/zinsights/`` renamed to ``zscaler/zins/``
  * Class ``ZInsightsService`` renamed to ``ZInsService``
  * ``client.zins`` is now the primary accessor; ``client.zinsights`` remains as a backward-compatible alias
  * All tests, documentation, examples, Makefile targets, and CI workflow updated accordingly

* (`#474 <https://github.com/zscaler/zscaler-sdk-python/pull/474>`_) - Renamed ``zidentity`` package to ``zid``:
  * Package ``zscaler/zidentity/`` renamed to ``zscaler/zid/``
  * Class ``ZIdentityService`` renamed to ``ZIdService``
  * ``client.zid`` is now the primary accessor; ``client.zidentity`` remains as a backward-compatible alias
  * All tests, documentation, examples, Makefile targets, and CI workflow updated accordingly

* (`#474 <https://github.com/zscaler/zscaler-sdk-python/pull/474>`_) - Added new ZBI (Zscaler Business Insights) REST service:
  * ``custom_apps`` - Full CRUD for custom application definitions (list, get, create, update, delete)
  * ``report_configs`` - Full CRUD for report configurations associated with custom apps
  * ``reports`` - List available reports and download report files (binary)
  * Access via `client.zbi` (OneAPI authentication only)
  * Models include ``CustomApp``, ``Signature``, ``ReportConfig``, ``DeliveryInformation``, ``ScheduleParams``, ``BackfillParams``
  * Base endpoint: `/bi/api/v1`
  * Service type ``bi`` mapped in ``request_executor.py``
  * Unit tests, Sphinx documentation, and Makefile targets

1.9.17 (March 12, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.10, v3.11, v3.12**

Breaking Changes
-----------------

- **Python 3.9 no longer supported.** Minimum required Python version is now 3.10. This change resolves dependency conflicts with `vcrpy` and `urllib3`.

Enhancements
-------------

* (`#467 <https://github.com/zscaler/zscaler-sdk-python/pull/467>`_) - Added ZPA Tag Controller resources:
  * ``tag_namespace`` - Tag namespaces: list, get, get_by_name, create, update, delete, update_namespace_status
  * ``tag_key`` - Tag keys (scoped to namespace): list, get, get_by_name, create, update, delete, bulk_update_status
  * ``tag_group`` - Tag groups: list, get, get_by_name, create, update, delete
  * Access via ``client.zpa.tag_namespace``, ``client.zpa.tag_key``, ``client.zpa.tag_group``

* (`#467 <https://github.com/zscaler/zscaler-sdk-python/pull/467>`_) - Added ZTB (Zero Trust Branch) package resources:
  * ``alarms`` - Alarms: list_alarms, get_alarm, create_alarm, update_alarm_patch, update_alarm_put, delete_alarm, bulk_acknowledge, bulk_acknowledge_all, bulk_ignore, bulk_ignore_all
  * ``api_keys`` - API Key Auth: list_api_keys, create_api_key, revoke_api_key
  * ``app_connector_config`` - App Connector Config: get_app_connector_config, create_app_connector_config, delete_app_connector
  * ``devices`` - Devices: list_active_devices, list_devices_by_category, get_device_tags, get_group_by_list, list_operating_systems, get_dhcp_history, get_device_details_v2, get_device_details_v3, get_filter_values, list_devices_group_by
  * ``groups_router`` - Groups Router: list_groups, get_group, create_group, update_group_patch, update_group_put, delete_group
  * ``template_router`` - Template Router: list_templates, get_template, create_template, update_template_put, delete_template, list_template_interfaces, list_template_names
  * Access via ``client.ztb.alarms``, ``client.ztb.api_keys``, ``client.ztb.app_connector_config``, ``client.ztb.devices``, ``client.ztb.groups_router``, ``client.ztb.template_router``, or via ``LegacyZTBClient`` for API key authentication

1.9.16 (February 16, 2026)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes:
-----------

(`#460 <https://github.com/zscaler/zscaler-sdk-python/pull/460>`_) - Fixed URLCategory model assigning function reference instead of calling `form_list` for `regex_patterns` and `regex_patterns_retaining_parent_category`

1.9.15 (February 13, 2026)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements:
-------------

(`#459 <https://github.com/zscaler/zscaler-sdk-python/pull/459>`_) - Added support to the following ZIA Endpoints:
    - Added `GET /customFileTypes` Retrieves the list of custom file types. Custom file types can be configured as rule conditions in different ZIA policies.
    - Added `POST /customFileTypes` Adds a new custom file type. 
    - Added `PUT /customFileTypes` Updates information for a custom file type based on the specified ID
    - Added `DELETE /customFileTypes/{id}` Deletes a custom file type based on the specified ID
    - Added `GET /customFileTypes/count` Retrieves the count of custom file types available
    - Added `GET /fileTypeCategories` Retrieves the list of all file types, including predefined and custom file types

(`#459 <https://github.com/zscaler/zscaler-sdk-python/pull/459>`_)  - Added new attributes `url_type`, `regex_patterns`,  and `regex_patterns_retaining_parent_category` to `zia_url_categories` resource to specify whether the category uses exact URLs or regex patterns. Supported values are `EXACT` and `REGEX`. See [Zscaler Release Notes](https://help.zscaler.com/zia/release-upgrade-summary-2026) for details. To enable this feature, contact Zscaler Support.

(`#459 <https://github.com/zscaler/zscaler-sdk-python/pull/459>`_) - Added new attributes to ZIA:
  * `ipscontrolpolicies`: `eunEnabled`, and `eunTemplateId`
  * `firewalldnscontrolpolicies`: `isWebEunEnabled` and `defaultDnsRuleNameUsed` 
  * `dlp_web_rules`: `eunTemplateId`

(`#459 <https://github.com/zscaler/zscaler-sdk-python/pull/459>`_) - Added new `tags` field to ZPA `applicationsegment`

(`#459 <https://github.com/zscaler/zscaler-sdk-python/pull/459>`_) - Added new attributes to all ZPA Application Segments:
  * `policyStyle` to enable `FQDN-to-IP Policy Evaluation`

Bug Fixes:
----------

(`#459 <https://github.com/zscaler/zscaler-sdk-python/pull/459>`_) - Fixed URL formatting parameter for ZIA resource `casb_dlp_rules`
(`#459 <https://github.com/zscaler/zscaler-sdk-python/pull/459>`_) - Fixed URL formatting parameter for ZIA function `update_dc_exclusion`. API requires the ID as JSON attribute and not as a parameter.

1.9.14 (February 10, 2026)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements:
-------------

Zscaler AI Guard
^^^^^^^^^^^^^^^^^^

(`#457 <https://github.com/zscaler/zscaler-sdk-python/pull/457>`_) - Added new Zscaler AI Guard API endpoints:

- ``/detection/execute-policy``
- ``/detection/resolve-and-execute-policy``

ZIA API
^^^^^^^

(`#457 <https://github.com/zscaler/zscaler-sdk-python/pull/457>`_) - Added new attributes `url_type`, `regex_patterns`,  and `regex_patterns_retaining_parent_category` to ZIA `url_categories` resource to specify whether the category uses exact URLs or regex patterns. Supported values are `EXACT` and `REGEX`. See `Zscaler Release Notes 2026 <https://help.zscaler.com/zia/release-upgrade-summary-2026>`_ for details. To enable this feature, contact Zscaler Support.


ZTW API
^^^^^^^

(`#457 <https://github.com/zscaler/zscaler-sdk-python/pull/457>`_) - Added ``DELETE`` method for ``forwarding_rules`` resource.

Bug Fixes:
----------

(`#457 <https://github.com/zscaler/zscaler-sdk-python/pull/457>`_) - Replaced ``flatdict`` dependency with internal ``flatten_dict``/``unflatten_dict`` helpers to fix build failures on ``setuptools 82+``. Thanks `@pankaj28843 <https://github.com/pankaj28843>`_ for reporting `#454 <https://github.com/zscaler/zscaler-sdk-python/issues/454>`_ and `@enza252 <https://github.com/enza252>`_ for the `initial implementation <https://github.com/zscaler/zscaler-sdk-python/pull/455>`_.


1.9.13 (January 22, 2026)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

(`#450 <https://github.com/zscaler/zscaler-sdk-python/pull/450>`_) - Added new attribute `dest_workload_groups_ids` to ZTW `forwarding_rules` resource 
(`#450 <https://github.com/zscaler/zscaler-sdk-python/pull/450>`_) - Added new CRUD functioins for ZTW `provisioning_url` resource api.
(`#450 <https://github.com/zscaler/zscaler-sdk-python/pull/450>`_) - Added new function `get_rule_type_label` to retrieves a list of rule labels based on the specified rule type


1.9.12 (January 19, 2026)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes:
-------------

(`#450 <https://github.com/zscaler/zscaler-sdk-python/pull/450>`_) - Added new pagination parameters to ZIA `url_filtering_rule`


1.9.11 (December 16, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes:
----------

(`#443 <https://github.com/zscaler/zscaler-sdk-python/pull/443>`_) - Removed extraneous Z-Insights domain modules (data_protection, genai, industry_peer, news_feed, risk_score, sandbox) that were incorrectly created for GraphQL types not exposed in the root Query. Z-Insights now correctly implements only the 6 queryable domains.

1.9.10 (December 16, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements:
-------------

Z-Insights Analytics API Support (GraphQL)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#442 <https://github.com/zscaler/zscaler-sdk-python/pull/442>`_) - Added comprehensive support for Z-Insights Analytics GraphQL API. Z-Insights provides unified real-time visibility into security analytics across web traffic, cyber security incidents, firewall activity, IoT devices, SaaS security, and Shadow IT discovery.

- Added ``client.zinsights`` service with domain-specific API clients:
    - ``web_traffic`` - Web traffic analytics (location, protocols, threat categories, trends)
    - ``cyber_security`` - Security incidents and threat analysis
    - ``firewall`` - Zero Trust Firewall traffic and actions
    - ``saas_security`` - Cloud Access Security Broker (CASB) reports
    - ``shadow_it`` - Discovered application analytics and risk assessment
    - ``iot`` - IoT device visibility and classification statistics
- Added GraphQL-specific error handling with ``GraphQLAPIError`` exception class
- Implemented comprehensive input models with DRY architecture:
    - ``StringFilter`` - Universal filter supporting eq, ne, in, nin operations
    - Base classes ``BaseNameFilterBy`` and ``BaseNameTotalOrderBy`` for code reuse
    - Domain-specific filters and ordering options for all API domains
- Added 14 enum types for type-safe API interactions (``SortOrder``, ``WebTrafficUnits``, ``TrendInterval``, etc.)
- Included 6 comprehensive example scripts demonstrating real-world usage patterns
- Full support for filtering, ordering, pagination, trend data, and nested GraphQL queries
- Compatible with OneAPI authentication only (OAuth2.0 via Zidentity)

1.9.9 (December 11, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes:
----------

(`#439 <https://github.com/zscaler/zscaler-sdk-python/pull/439>`_) - Fixed ZPA legacy client `Retry-After` header parsing for non-standard format with 's' suffix (e.g., `"8s"` instead of `"8"`).
(`#439 <https://github.com/zscaler/zscaler-sdk-python/pull/439>`_) - Fixed ZIA legacy client `Retry-After` header parsing for format with " seconds" suffix (e.g., `"0 seconds"`).
(`#439 <https://github.com/zscaler/zscaler-sdk-python/pull/439>`_) - Fixed ZTW legacy client `Retry-After` header parsing for format with " seconds" suffix (e.g., `"0 seconds"`).

1.9.8 (December 10, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes:
----------

(`#438 <https://github.com/zscaler/zscaler-sdk-python/pull/438>`_) - Fixed ZPA Legacy Client missing 429 rate limiting handling. The `send()` method now properly retries on 429 responses using `retry-after` header with fallback to default 2 seconds.
(`#438 <https://github.com/zscaler/zscaler-sdk-python/pull/438>`_) - Added unit tests for legacy client rate limiting across all legacy clients (ZPA, ZIA, ZCC, ZDX, ZTW, ZWA).


1.9.7 (December 8, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Bug Fixes:
----------

(`#437 <https://github.com/zscaler/zscaler-sdk-python/pull/437>`_) - Fixed 204 No Content responses returning `None` for response object, now returns `ZscalerAPIResponse` with status code accessible via `response.get_status()`.
(`#437 <https://github.com/zscaler/zscaler-sdk-python/pull/437>`_) - Fixed ZPA update operations returning objects with `id=None` due to empty response body handling.

1.9.6 (December 2, 2025)
---------------------------

Notes
-----


- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements:
-------------

(`#433 <https://github.com/zscaler/zscaler-sdk-python/pull/433>`_) - Added External Attach Surface Management(EASM) Endpoints

Bug Fixes:
----------

(`#433 <https://github.com/zscaler/zscaler-sdk-python/pull/433>`_) - Fixed missing `creation_time`, `modified_time`, `modified_by` attributes in ZPA `ApplicationSegments` model.
(`#433 <https://github.com/zscaler/zscaler-sdk-python/pull/433>`_) - Fixed missing `id` attribute in ZCC `PolicyExtension` model causing `AttributeError`.
(`#433 <https://github.com/zscaler/zscaler-sdk-python/pull/433>`_) - Fixed ZCC camelCase edge cases in `helpers.py` for attributes like `truncateLargeUDPDNSResponse`, `enforceSplitDNS`, `packetTunnelExcludeListForIPv6`.
(`#433 <https://github.com/zscaler/zscaler-sdk-python/pull/433>`_) - Added `device_type` parameter mapping support in ZCC `zcc_param_mapper`.


1.9.5 (November 26, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements:
-------------

(`#428 <https://github.com/zscaler/zscaler-sdk-python/pull/428>`_) - Added VCR-based integration testing with recorded HTTP cassettes for faster, deterministic test execution.

1.9.4 (November 26, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements:
-------------------

(`#427 <https://github.com/zscaler/zscaler-sdk-python/pull/427>`_) - Added VCR-based integration testing with recorded HTTP cassettes for faster, deterministic test execution.

1.9.3 (November 25, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.9, v3.10, v3.11, v3.12**

Enhancements:
-------------

(`#426 <https://github.com/zscaler/zscaler-sdk-python/pull/426>`_) - Added official support for Python 3.12.

Bug Fixes:
----------

(`#426 <https://github.com/zscaler/zscaler-sdk-python/pull/426>`_) - Fixed pagination `has_next()` returning `True` for flat list API responses causing infinite loops.
(`#426 <https://github.com/zscaler/zscaler-sdk-python/pull/426>`_) - Added missing parameter `type` to ZIA `url_categories`


1.9.2 (November 18, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes:
----------

(`#423 <https://github.com/zscaler/zscaler-sdk-python/pull/423>`_) - Fixed type hints for Cloud Firewall list functions.

New ZIA Endpoint - Traffic Capture Policy
----------------------------------------------

(`#423 <https://github.com/zscaler/zscaler-sdk-python/pull/423>`_) - Added the following new ZIA Endpoints
    - Added `GET /trafficCaptureRules` Retrieves the list of Traffic Capture policy rules
    - Added `GET /trafficCaptureRules/{ruleId}` Retrieves the Traffic Capture policy rule based on the specified rule ID
    - Added `PUT /trafficCaptureRules/{ruleId}` Updates information for the Traffic Capture policy rule based on the specified rule ID
    - Added `DELETE /trafficCaptureRules/{ruleId}` Deletes the Traffic Capture policy rule based on the specified rule ID
    - Added `GET /trafficCaptureRules/count` Retrieves the rule count for Traffic Capture policy based on the specified search criteria
    - Added `GET /trafficCaptureRules/order` Retrieves the rule order information for the Traffic Capture policy
    - Added `GET /trafficCaptureRules/ruleLabels` Retrieves the list of rule labels associated with the Traffic Capture policy rules

1.9.1 (November 7, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes:
----------

(`#413 <https://github.com/zscaler/zscaler-sdk-python/pull/413>`_) - Ensure legacy service accessors in `oneapi_client.py` raise a clear error when no legacy helper is supplied, preventing `None` from leaking to callers.

(`#413 <https://github.com/zscaler/zscaler-sdk-python/pull/413>`_) - Added missing `python-jose` dependency to the documentation build so Read the Docs renders SDK pages correctly.

## 1.9.0 (November 3, 2025)

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

New ZPA Endpoint - Application Server Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /server/summary` Get all the configured application servers Name and IDs

New ZPA Endpoint - Application Segment Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /application/{applicationId}/mappings` Get the application segment mapping details
    - Added `DELETE /application/{applicationId}/deleteAppByType` Delete a BA/Inspection and PRA Application
    - Added `POST /application/{applicationId}/validate` Validate conflicting wildcard domain names. Expect the applicationID to be populated in the case of update
    - Added `GET /application/configured/count` Returns the count of configured application Segment for the provided customer between the date range passed in request body.
    - Added `GET /application/count/currentAndMaxLimit` get current Applications count of domains and maxLimit configured for a given customer

New ZPA Endpoint - App Connector Group
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /appConnectorGroup/summary` Get all the configured App Connector Group id and name.

New ZPA Endpoint - Branch Connector Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /branchConnector` Get all BranchConnectors configured for a given customer.

New ZPA Endpoint - Branch Connector Group Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /branchConnectorGroup/summary` Get all branch connector group id and names configured for a given customer.
    - Added `GET /branchConnectorGroup` Get all configured Branch Connector Groups.

New ZPA Endpoint - Browser Protection Profile Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /activeBrowserProtectionProfile` Get the active browser protection profile details for the specified customer.
    - Added `GET /browserProtectionProfile` Gets all configured browser protection profiles for the specified customer.
    - Added `PUT /browserProtectionProfile/setActive/{browserProtectionProfileId}` Updates a specified browser protection profile as active for the specified customer.

New ZPA Endpoint - Customer Config Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /config/isZiaCloudConfigAvailable` Check if zia cloud config for a given customer is available.
    - Added `GET /config/ziaCloudConfig` Get zia cloud service config for a given customer.
    - Added `POST /config/ziaCloudConfig` Add or update zia cloud service config for a given customer.
    - Added `GET /sessionTerminationOnReauth` Get session termination on reauth for a given customer.
    - Added `PUT /sessionTerminationOnReauth` Add /update boolean value for session termination on reauth.

New ZPA Endpoint - Customer DR Tool Version Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /customerDRToolVersion` Fetch latest the Customer Support DR Tool Versions sorted by latest filter

New ZPA Endpoint - Customer Version Profile Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /versionProfiles/{versionProfileId}` Update Version Profile for customer

New ZPA Endpoint - Cloud Connector Group Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /cloudConnectorGroup/summary` Get all edge connector group id and names configured for a given customer

New ZPA Endpoint - Extranet Resource Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /extranetResource/partner` Get all extranet resources

New ZPA Endpoint - Machine Group Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /machineGroup/summary` Get all Machine Group Id and Names configured for a given customer

New ZPA Endpoint - Managed Browser Profile Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /managedBrowserProfile/search` Gets all the managed browser profiles for a customer

New ZPA Endpoint - Provisioning Key Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /associationType/{associationType}/zcomponent/{zcomponentId}/provisioningKey` get provisioningKey details by zcomponentId for associationType.

New ZPA Endpoint - OAuth User Code Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `POST /{associationType}/usercodes` Verifies the provided list of user codes for a given component provisioning.
    - Added `POST /{associationType}/usercodes/status` Adds a new Provisioning Key for the specified customer.

New ZPA Endpoint - Policy-Set Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /riskScoreValues` Gets values of risk scores for the specified customer.
    - Added `GET /policySet/rules/policyType/{policyType}/count` For a customer, get count of policy rules for a given policy type. Providing only endtime would give cumulative count till the endTime.Providing both startTime and endtime would give count between that time period.Not Providing startTime and endtime would give overall count.
    - Added `GET /policySet/rules/policyType/{policyType}/application/{applicationId}` Gets paginated policy rules for the specified policy type by application id

New ZPA Endpoint - Server Group Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /serverGroup/summary` Get all Server Group id and names configured for a given customer

New ZPA Endpoint - Step up Auth Level Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /stepupauthlevel/summary` Get a step up auth levels.

New ZPA Endpoint - User Portal AUP Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /userportal/aup/{id}` Get user portal aup
    - Added `PUT /userportal/aup/{id}` Update user portal aup
    - Added `DELETE /userportal/aup/{id}` Delete user portal aup
    - Added `GET /userportal/aup` Get all AUPs configured for a given customer
    - Added `POST /userportal/aup` Add a new aup for a given customer.

New ZPA Endpoint - ZPN Location Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /location/extranetResource/{zpnErId}`
    - Added `PUT /location/summary` Get all Location id and names configured for a given customer.

New ZPA Endpoint - ZPN Location Group Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /locationGroup/extranetResource/{zpnErId}`

New ZPA Endpoint - Workload Tag Group Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZPA Endpoints
    - Added `GET /workloadTagGroup/summary`

New ZTW Endpoint - Partner Integrations - Public Account Info
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZTW Endpoints
    - Added `GET /publicCloudInfo` - Retrieves the list of AWS accounts with metadata
    - Added `POST /publicCloudInfo` - Creates a new AWS account with the provided account and region details.
    - Added `GET /publicCloudInfo/cloudFormationTemplate` - Retrieves the CloudFormation template URL.
    - Added `GET /publicCloudInfo/count` - Retrieves the total number of AWS accounts.
    - Added `POST /publicCloudInfo/generateExternalId` - Creates an external ID for an AWS account.
    - Added `GET /publicCloudInfo/lite` - Retrieves basic information about the AWS cloud accounts
    - Added `GET /publicCloudInfo/supportedRegions` - Retrieves a list of AWS regions supported for workload discovery settings (WDS).
    - Added `GET /publicCloudInfo/{id}` - Retrieves the existing AWS account details based on the provided ID.
    - Added `PUT /publicCloudInfo/{id}` - Updates the existing AWS account details based on the provided ID.
    - Added `DELETE /publicCloudInfo/{id}` - Removes a specific AWS account based on the provided ID.
    - Added `DELETE /publicCloudInfo/{id}/changeState` - Enables or disables a specific AWS account in all regions based on the provided ID.

New ZTW Endpoint - Partner Integrations - Workload Discovery Service
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZTW Endpoints
    - Added `GET /discoveryService/workloadDiscoverySettings` - Retrieves the workload discovery service settings.
    - Added `PUT /discoveryService/{id}/permissions` - Verifies the specified AWS account permissions using the discovery role and external ID.

New ZTW Endpoint - Partner Integrations - Account Groups
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added the following new ZTW Endpoints
    - Added `GET /accountGroups` - Retrieves the details of AWS account groups with metadata.
    - Added `POST /accountGroups` - Creates an AWS account group. You can create a maximum of 128 groups in each organization. 
    - Added `GET /accountGroups/count` - Retrieves the total number of AWS account groups.
    - Added `GET /accountGroups/lite` - Retrieves the ID and name of all the AWS account groups.
    - Added `PUT /accountGroups/{id}` - Updates the existing AWS account group details based on the provided ID.
    - Added `DELETE /accountGroups/{id}` - Removes a specific AWS account group based on the provided ID.

Enhancements
------------

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added comprehensive type hints to ~856 API methods across all packages (ZIA, ZPA, ZCC, ZDX, ZTW, ZWA, ZIdentity) enabling IDE autocomplete and intellisense support. Introduced `APIResult[T]` type alias for standardized return type annotations.

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Fixed `check_static_ip` method to correctly return `is_valid=True` when IP is available. The method now properly handles HTTP 200 responses with plain text "SUCCESS" body, ignoring non-JSON response errors that were incorrectly causing the validation to fail. 

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added support for ZPA filtering API format in search parameters. Simple search strings are automatically converted to `name+EQ+<value>` format for exact name matching, while advanced filter formats (e.g., `enabled+EQ+true`) can be provided explicitly. This resolves issues where search terms containing keywords like "Segment" were incorrectly interpreted as filter operands.

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Added automatic `x-partner-id` header injection for all API requests when `partnerId` is provided in the configuration. The header is automatically included in all requests across OneAPI and Legacy clients (ZIA, ZPA, ZTW, ZCC, ZDX, ZWA) when `partnerId` is specified via config dictionary or `ZSCALER_PARTNER_ID` environment variable.

Bug Fixes:
---------------

(`#410 <https://github.com/zscaler/zscaler-sdk-python/pull/410>`_) - Fixed context manager deauthentication for ZTW and ZIA services to only trigger on mutations (POST/PUT/DELETE operations). GET-only sessions no longer invoke unnecessary deauthentication, improving performance and reducing API calls.

1.8.5 (October 8, 2025)
---------------------------

Notes
------

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Security Enhancements:
---------------------------

(`#396 <https://github.com/zscaler/zscaler-sdk-python/pull/396>`_) - Added RSA key strength validation for OAuth JWT authentication. The SDK now enforces a minimum 2048-bit key size for RSA private keys (NIST recommendation), rejecting weak keys with clear error messages.

(`#396 <https://github.com/zscaler/zscaler-sdk-python/pull/396>`_) - Migrated from PyJWT to python-jose for consistency with the Go SDK. This addresses CWE-326 concerns and is transparent to users (API compatible).

* Added comprehensive security documentation (`SECURITY.md`) with JWT library assessment, security best practices, and key management recommendations.

1.8.4 (October 2, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

(`#393 <https://github.com/zscaler/zscaler-sdk-python/pull/393>`_) - Fixed ZIA pagination to use correct API parameter names (`page` and `pageSize` instead of `pageNumber`). Removed forced default page sizes to respect each API's native defaults (ZIA: 100, ZPA: 20). Improved pagination termination logic to stop when partial pages are returned, preventing unnecessary API calls.

(`#393 <https://github.com/zscaler/zscaler-sdk-python/pull/393>`_) - Fixed `check_static_ip()` method to correctly return `True` for available IPs (HTTP 200 "SUCCESS") instead of treating the plain text response as an error. The method now properly validates IP availability by checking the actual HTTP status code.

(`#393 <https://github.com/zscaler/zscaler-sdk-python/pull/393>`_) - Fixed regex escape sequence deprecation warnings in `dlp_dictionary.py` docstrings by using raw strings (`r"""`).

1.8.3 (September 22, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

(`#384 <https://github.com/zscaler/zscaler-sdk-python/pull/384>`_) - Fixed ZTW EC Group endpoint misplaced formatting. (`#Issue <https://github.com/zscaler/zscaler-sdk-python/pull/384>`_)

1.8.2 (September 18, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

(`#380 <https://github.com/zscaler/zscaler-sdk-python/pull/380>`_) - Added `.get()` method to `ZscalerObject` base class to support dictionary-like access with default values. This resolves issues where users expected `.get()` method to be available on returned objects from API calls like `list_segments()`.

1.8.1 (September 18, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**


Bug Fixes
-----------

(`#378 <https://github.com/zscaler/zscaler-sdk-python/pull/378>`_) - Enhanced `download_disable_reasons` function with support for date range filtering, OS type filtering, and timezone specification. Added automatic date format validation and conversion to ZCC API format (YYYY-MM-DD HH:MM:SS GMT). Extended `zcc_param_mapper` decorator to handle new parameters: `start_date`, `end_date`, and `time_zone`.

(`#378 <https://github.com/zscaler/zscaler-sdk-python/pull/378>`_) - Fixed ZPA pagination issue where subsequent pages used inconsistent page sizes, causing data gaps. Removed automatic pagesize override for ZPA service to let API handle its own default behavior, ensuring consistent pagination throughout all pages.

Enhancements
--------------

(`#378 <https://github.com/zscaler/zscaler-sdk-python/pull/378>`_) - Added new ZPA model `DesktopPolicyMappingsDTO` and enhanced policy set controllers (v1 and v2) with `device_posture_failure_notification_enabled` and `desktopPolicyMappings` attributes for improved desktop policy management.

1.8.0 (September 12, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

NEW ZIA Endpoints
^^^^^^^^^^^^^^^^^^^^^^^

(`#370 <https://github.com/zscaler/zscaler-sdk-python/pull/370>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /virtualZenNodes` Retrieves the ZIA Virtual Service Edge for an organization
    - Added `GET /virtualZenNodes/{id}` Retrieves the ZIA Virtual Service Edge for an organization based on the specified ID
    - Added `POST /virtualZenNodes` Adds a ZIA Virtual Service Edge for an organization
    - Added `PUT /virtualZenNodes/{id}` Updates the ZIA Virtual Service Edge for an organization based on the specified ID
    - Added `DELETE /virtualZenNodes/{id}` Deletes the ZIA Virtual Service Edge for an organization based on the specified ID

(`#370 <https://github.com/zscaler/zscaler-sdk-python/pull/370>`_)  - Added the following new ZIA API Endpoints:
    - Added `GET /workloadGroups/{id}` Retrieves the workload group based on the specified ID
    - Added `POST /workloadGroups` Adds a workload group for an organization
    - Added `PUT /workloadGroups/{id}` Updates the workload group for an organization based on the specified ID
    - Added `DELETE /workloadGroups/{id}` Updates the workload group based on the specified ID

(`#370 <https://github.com/zscaler/zscaler-sdk-python/pull/370>`_)  - Added the following new ZIA API Endpoints:
    - Added `GET /casbTenant/scanInfo` Retrieves the SaaS Security Scan Configuration information

NEW ZPA Endpoints
^^^^^^^^^^^^^^^^^^^

(`#370 <https://github.com/zscaler/zscaler-sdk-python/pull/370>`_) - Added the following new ZPA API Endpoints:
    - Added `GET /application/bulkUpdateMultiMatch` Update multimatch feature in multiple application segments.
    - Added `GET /application/multimatchUnsupportedReferences` Get the unsupported feature references for multimatch for domains.

Bug Fixes
-----------

(`#370 <https://github.com/zscaler/zscaler-sdk-python/pull/370>`_)  -  Fixed ZIA service deauthentication to only occur for POST/PUT/DELETE requests, not GET requests. This improves efficiency by avoiding unnecessary deauthentication calls for read-only operations.


1.7.9 (September 4, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
--------------

* (`#365 <https://github.com/zscaler/zscaler-sdk-python/pull/365>`_) - Enhanced session management for ZIA Legacy client to handle 5-minute idle timeout with proactive session validation and refresh capabilities

Please refer to the (`Developer Guide <https://help.zscaler.com/zia/getting-started-zia-api#CreateSession>`_) for more details.


1.7.8 (August 29, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

* (`#360 <https://github.com/zscaler/zscaler-sdk-python/pull/360>`_)- Fixed non standard camelCase attribute `surrogateIPEnforcedForKnownBrowsers` in ZIA `location_management` model to ensure proper value parsing during response.


1.7.7 (August 27, 2025)
---------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

* (`#360 <https://github.com/zscaler/zscaler-sdk-python/pull/360>`_)- Fixed non standard camelCase attribute `surrogateIPEnforcedForKnownBrowsers` in ZIA `location_management` model to ensure proper value parsing during response.

Enhancements
--------------

* (`#360 <https://github.com/zscaler/zscaler-sdk-python/pull/360>`_) - Included the following new request parameters in ZIA Cloud Firewall at the `list_rules` function
    - `rule_name` - Filters rules based on rule names using the specified keywords
    - `rule_label` - Filters rules based on rule labels using the specified keywords
    - `rule_order` - Filters rules based on rule order using the specified keywords
    - `rule_description` - Filters rules based on rule descriptions using the specified keywords
    - `rule_action` - Filters rules based on rule actions using the specified keywords
    - `location` - Filters rules based on locations using the specified keywords
    - `department` - Filters rules based on user departments using the specified keywords
    - `group` - Filters rules based on user groups using the specified keywords
    - `user` - Filters rules based on users using the specified keywords
    - `device` - Filters rules based on devices using the specified keywords
    - `device_group` - Filters rules based on device groups using the specified keywords
    - `device_trust_level` - Filters rules based on device trust levels using the specified keywords
    - `src_ips` - Filters rules based on source IP addresses using the specified keywords
    - `dest_addresses` - Filters rules based on destination IP addresses using the specified keywords
    - `src_ip_groups` - Filters rules based on source IP groups using the specified keywords
    - `dest_ip_groups` - Filters rules based on destination IP groups using the specified keywords
    - `nw_application` - Filters rules based on network applications using the specified keywords
    - `nw_services` - Filters rules based on network services using the specified keywords
    - `dest_ip_categories` - Filters rules based on destination URL categories using the specified keywords
    - `page` - Specifies the page offset
    - `page_size` - Specifies the page size. The default size is set to 5,000, if not specified

1.7.6 (August 12, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
--------------

* (`#356 <https://github.com/zscaler/zscaler-sdk-python/pull/356>`_) - Enhanced OAuth token management with improved caching and simplified expiration handling for OneAPI clients:
  - **Token Caching**: Added optional in-memory token caching with configurable TTL/TTI for improved performance
  - **Simplified Token Expiration**: Implemented natural token expiration handling using `expires_in` attribute from OAuth responses
  - **Cache Key Generation**: Unique cache keys based on client configuration to prevent conflicts
  - **Token Information Monitoring**: Added `get_token_info()` method for real-time token status monitoring
  - **Legacy Client Compatibility**: Enhanced OAuth client gracefully handles legacy client configurations without affecting existing functionality
  - **Singleton Pattern**: OAuth instances are shared across requests with the same configuration for optimal resource usage
  - **Error Handling**: Improved error handling for cache operations and configuration validation
  - **Security-First Approach**: In-memory caching only, no token persistence to disk, following industry best practices
  - **Comprehensive Testing**: Added complete test suite (`tests/test_enhanced_oauth_client.py`) with 12 test cases covering all OAuth functionality

Bug Fixes
-----------

* (`#356 <https://github.com/zscaler/zscaler-sdk-python/pull/356>`_) - Fixed `dlp_engines` attribute within the `ZIA` `dlp_web_rules` model to ensure attribute is correctly parsed during API response.

1.7.5 (August 12, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

New ZIA Endpoint - Activation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) Added the following new ZIA API Endpoints:
    - Added `GET /eusaStatus/latest` Retrieves the End User Subscription Agreement (EUSA) acceptance status
    - Added `PUT /eusaStatus/{eusaStatusId}` Updates the EUSA status based on the specified status ID

Bug Fixes
-----------

* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) ZIA: Fixed deauthentication URL construction for production cloud to use `https://api.zsapi.net`, and non-production to use `https://api.<cloud>.zsapi.net`. This resolves DNS errors like `api.%7bself.cloud%7d.zsapi.net` during context exit.
* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) ZIA: Deauthentication is now only triggered after mutating requests (POST/PUT/DELETE). GET-only flows will skip deauth to avoid unnecessary calls.
* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) ZIA: Treat HTTP 204 as a successful deauthentication response in addition to 200.
* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) Fixed PAC file validation endpoint to send raw data without encoding or escaping, ensuring proper transmission of PAC file content for validation.
* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) Fixed ZCC `get_device_details()` method to handle mixed snake_case/camelCase API responses and return properly populated DeviceDetails object

Enhancements
--------------

* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) ZIA: Include a new `dlpContentLocationsScopes` attribute in the WebDlpRule model used in `/webDlpRules` endpoints
* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) ZIA: Include a new `passwordProtected` attribute in the File Type Rules model used in `/fileTypeRules` endpoints  
* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) ZIA: Include a new new query parameter `fetchLocations` is available for the `GET /locations/groups` endpoint


1.7.4 (August 12, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

New ZIA Endpoint - Activation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) Added the following new ZIA API Endpoints:
    - Added `GET /eusaStatus/latest` Retrieves the End User Subscription Agreement (EUSA) acceptance status
    - Added `PUT /eusaStatus/{eusaStatusId}` Updates the EUSA status based on the specified status ID

Bug Fixes
-----------

* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) ZIA: Fixed deauthentication URL construction for production cloud to use `https://api.zsapi.net`, and non-production to use `https://api.<cloud>.zsapi.net`. This resolves DNS errors like `api.%7bself.cloud%7d.zsapi.net` during context exit.
* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) ZIA: Deauthentication is now only triggered after mutating requests (POST/PUT/DELETE). GET-only flows will skip deauth to avoid unnecessary calls.
* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) ZIA: Treat HTTP 204 as a successful deauthentication response in addition to 200.
* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) Fixed PAC file validation endpoint to send raw data without encoding or escaping, ensuring proper transmission of PAC file content for validation.
* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) Fixed ZCC `get_device_details()` method to handle mixed snake_case/camelCase API responses and return properly populated DeviceDetails object

Enhancements
--------------

* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) ZIA: Include a new `dlpContentLocationsScopes` attribute in the WebDlpRule model used in `/webDlpRules` endpoints
* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) ZIA: Include a new `passwordProtected` attribute in the File Type Rules model used in `/fileTypeRules` endpoints  
* (`#354 <https://github.com/zscaler/zscaler-sdk-python/pull/354>`_) ZIA: Include a new new query parameter `fetchLocations` is available for the `GET /locations/groups` endpoint


1.7.3 (August 6, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
-------------

* (`#345 <https://github.com/zscaler/zscaler-sdk-python/pull/345>`_) - Fixed ZDX models and on demand pagination via `next_offset` parameter
* (`#345 <https://github.com/zscaler/zscaler-sdk-python/pull/345>`_) - Added new ZDX Endpoint `/snapshot/alert`



1.7.2 (August 5, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

* (`#343 <https://github.com/zscaler/zscaler-sdk-python/pull/343>`_) - Fixed Zidentity pagination support to properly handle API responses with `records` field and pagination metadata


1.7.1 (August 5, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

* (`#343 <https://github.com/zscaler/zscaler-sdk-python/pull/343>`_) - Fixed Zidentity pagination support to properly handle API responses with `records` field and pagination metadata

1.7.0 (August 2, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

NEW Enhancement - ZIdentity API Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
* (`#341 <https://github.com/zscaler/zscaler-sdk-python/pull/341>`_): Zscaler [Zidentity](https://help.zscaler.com/zidentity/what-zidentity) API is now available and is supported by this SDK. See [Documentation](https://zscaler-sdk-python.readthedocs.io/en/latest/?badge=latest) for authentication instructions.

ZIdentity API Client
^^^^^^^^^^^^^^^^^^^^^^

* (`#341 <https://github.com/zscaler/zscaler-sdk-python/pull/341>`_) - Added the following new ZIdentity API Endpoints:
    - Added `GET /api-clients` Retrieves a paginated list of API clients.
    - Added `GET /api-clients/{id}` Retrieves detailed information about a specific API client using its ID.
    - Added `POST /api-clients` Creates a new API client with authentication settings and assigned roles.
    - Added `PUT /api-clients/{id}` Updates the existing API client details based on the provided ID.
    - Added `DELETE /api-clients/{id}` Removes an existing API client from the system.
    - Added `GET /api-clients/{id}/secrets` Retrieves a list of secrets associated with a specific API client using its ID.
    - Added `POST /api-clients/{id}/secrets` Creates and associates a new secret with a specified API client ID
    - Added `DELETE /api-clients/{id}/secrets/{secretId}` Removes a specific secret associated with an API client using the Client ID and secret ID

ZIdentity Groups
^^^^^^^^^^^^^^^^^^^^

* (`#341 <https://github.com/zscaler/zscaler-sdk-python/pull/341>`_) - Added the following new ZIdentity API Endpoints:
    - Added `GET /groups` Retrieves a paginated list of groups with optional query parameters for pagination and filtering by group name or dynamic group status
    - Added `GET /groups/{id}` Retrieves detailed information about a specific group using its unique identifier ID
    - Added `POST /groups` Creates a new group with the specified name and description.
    - Added `PUT /groups/{id}` Update an existing group based on the provided group ID.
    - Added `DELETE /groups/{id}` Deletes an existing group based on the provided group ID.
    - Added `GET /groups/{id}/users` Retrieves the list of users details for a specific group using the group ID.
    - Added `POST /groups/{id}/users` Adds users to an existing group using the unique identifier ID of the group.
    - Added `PUT /groups/{id}/users` Replaces the list of users in a specific group using the group ID.
    - Added `POST /groups/{id}/users/{userId}` Adds a specific user to an existing group using the group ID and the user ID.
    - Added `DELETE /groups/{id}/users/{userId}` Removes a specific user from an existing group using the group ID and the user ID.

ZIdentity Users
^^^^^^^^^^^^^^^^^^^^

* (`#341 <https://github.com/zscaler/zscaler-sdk-python/pull/341>`_) - Added the following new ZIdentity API Endpoints:
    - Added `GET /users` Retrieves a list of users with optional query parameters for pagination and filtering.
    - Added `POST /users` Creates a new user using the provided details.
    - Added `GET /users/{id}` Retrieves detailed information about a specific user using the provided user ID.
    - Added `PUT /users/{id}` Updates the details of an existing user based on the provided user ID.
    - Added `DELETE /users/{id}` Deletes an existing user from the system by the provided user ID.
    - Added `GET /users/{id}/groups` Retrieves a paginated list of groups associated with a specific user ID.

ZIdentity Entitlements
^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#341 <https://github.com/zscaler/zscaler-sdk-python/pull/341>`_) - Added the following new ZIdentity API Endpoints:
    - Added `GET /users/{id}/admin-entitlements` Retrieves the administrative entitlements for a specific user by their user ID.
    - Added `GET /users/{id}/service-entitlements` Retrieves service entitlements for a specified user ID.

ZIdentity Resource Servers
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#341 <https://github.com/zscaler/zscaler-sdk-python/pull/341>`_) - Added the following new ZIdentity API Endpoints:
    - Added `GET /resource-servers` Retrieves a paginated list of resource servers with an optional query parameters for pagination.
    - Added `GET /resource-servers/{id}` Retrieves details about a specific resource server using the server ID

New ZIA Endpoint - Cloud-to-Cloud DLP Incident Receiver
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#341 <https://github.com/zscaler/zscaler-sdk-python/pull/341>`_) Added the following new ZIA API Endpoints:
    - Added `GET cloudToCloudIR` Retrieves the list of DLP Incident Receivers configured for Cloud-to-Cloud Incident Forwarding
    - Added `GET cloudToCloudIR/{id}` Retrieves the list of DLP Incident Receivers configured for Cloud-to-Cloud Incident Forwarding
    - Added `GET cloudToCloudIR/lite` Retrieves the list of DLP Incident Receivers configured for Cloud-to-Cloud DLP Incident Forwarding with a subset of information for each Incident Receiver
    - Added `GET cloudToCloudIR/count` Retrieves the number of DLP Incident Receivers configured for Cloud-to-Cloud Incident Forwarding
    - Added `GET cloudToCloudIR/config/{id}/validateDelete` Validates the specified cloud storage configuration (e.g., Amazon S3 bucket configuration) of a Cloud-to-Cloud DLP Incident Receiver

Bug Fixes
-----------

* (`#341 <https://github.com/zscaler/zscaler-sdk-python/pull/341>`_) Removed `@staticmethod` from `check_response_for_error` function.

Documentation
--------------

* (`#341 <https://github.com/zscaler/zscaler-sdk-python/pull/341>`_) Updated README and other documention. Include Sandbox client instantition examples.

## 1.6.0 (July 30, 2025)

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

New ZPA Endpoint - Admin SSO Configuration Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#338 <https://github.com/zscaler/zscaler-sdk-python/pull/338>`_) Added the following new ZPA API Endpoints:
    - Added `GET /v2/ssoLoginOptions` Get SSO Login Details
    - Added `POST /v2/ssoLoginOptions` Updates SSO Options for customer

New ZPA Endpoint - C2C IP Ranges
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#338 <https://github.com/zscaler/zscaler-sdk-python/pull/338>`_) Added the following new ZPA API Endpoints:
    - Added `POST /v2/ipRanges/search` Get the IP Range by `page` and `pageSize`
    - Added `GET /v2/ipRanges` Get All the IP Range
    - Added `POST /v2/ipRanges` Add new IP Range
    - Added `GET /v2/ipRanges/{ipRangeId}` Get the IP Range Details
    - Added `PUT /v2/ipRanges/{ipRangeId}` Update the IP Range Details
    - Added `DELETE /v2/ipRanges/{ipRangeId}` Delete IP Range

New ZPA Endpoint - API Keys
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#338 <https://github.com/zscaler/zscaler-sdk-python/pull/338>`_) Added the following new ZPA API Endpoints:
    - Added `GET /apiKeys` Get all apiKeys details
    - Added `POST /apiKeys` Create api keys for customer
    - Added `GET /apiKeys/{id}` Get apiKeys details by ID
    - Added `PUT /apiKeys/{id}` Update apiKeys by ID
    - Added `DELETE /apiKeys/{id}` Delete apiKeys

New ZPA Endpoint - Customer Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#338 <https://github.com/zscaler/zscaler-sdk-python/pull/338>`_) Added the following new ZPA API Endpoints:
    - Added `GET /v2/associationtype/{type}/domains` Get domains for a customer
    - Added `POST /v2/associationtype/{type}/domains` Add or update domains for a customer.

New ZPA Endpoint - NPClient
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#338 <https://github.com/zscaler/zscaler-sdk-python/pull/338>`_) Added the following new ZPA API Endpoints:
    - Added `GET /vpnConnectedUsers` Get all applications configuired for a given customer

New ZPA Endpoint - Private Cloud Controller Group
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#338 <https://github.com/zscaler/zscaler-sdk-python/pull/338>`_) Added the following new ZPA API Endpoints:
    - Added `GET /privateCloudControllerGroup` Get details of all configured Private Cloud Controller Groups
    - Added `POST /privateCloudControllerGroup` Add a new Private Cloud Controller Groups
    - Added `GET /privateCloudControllerGroup/{privateCloudControllerGroupId}` Get the Private Cloud Controller Group details for the specified ID
    - Added `PUT /privateCloudControllerGroup/{privateCloudControllerGroupId}` Update the Private Cloud Controller Group details for the specified ID
    - Added `DELETE /privateCloudControllerGroup/{privateCloudControllerGroupId}` Delete the Private Cloud Controller Group for the specified ID
    - Added `DELETE /privateCloudControllerGroup/summary` Get all the configured Private Cloud Controller Group ID and Name

New ZPA Endpoint - Private Cloud Controller Group
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#338 <https://github.com/zscaler/zscaler-sdk-python/pull/338>`_) Added the following new ZPA API Endpoints:
    - Added `GET /privateCloudController` Get all the configured Private Cloud Controller details
    - Added `PUT /privateCloudController/{privateCloudControllerGroupId}/restart` Trigger restart of the Private Cloud Controller
    - Added `GET /privateCloudController/{privateCloudControllerId}` Gets the Private Cloud Controller details for the specified ID.
    - Added `PUT /privateCloudController/{privateCloudControllerId}` Updates the Private Cloud Controller for the specified ID
    - Added `DELETE /privateCloudController/{privateCloudControllerId}` Delete the Private Cloud Controller for the specified ID

New ZPA Endpoint - User Portal Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#338 <https://github.com/zscaler/zscaler-sdk-python/pull/338>`_) Added the following new ZPA API Endpoints:
    - Added `GET /userPortal` Get all configured User Portals
    - Added `GET /userPortal/{id}` Get User Portal for the specified ID
    - Added `PUT /userPortal/{Id}` Update User Portal for the specified ID
    - Added `POST /userPortal` Add a new User Portal
    - Added `DELETE /userPortal/{Id}` Delete a User Portal

New ZPA Endpoint - User Portal Link Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#338 <https://github.com/zscaler/zscaler-sdk-python/pull/338>`_) Added the following new ZPA API Endpoints:
    - Added `GET /userPortalLink` Get all configured User Portal Links
    - Added `GET /userPortalLink/{id}` Get User Portal Link for the specified ID
    - Added `GET /userPortalLink/userPortal/{portalId}` Get User Portal Link for a given portal
    - Added `PUT /userPortalLink/{Id}` Update User Portal Link for the specified ID
    - Added `POST /userPortalLink` Add a new User Portal Link
    - Added `POST /userPortalLink/bulk` Add list of User Portal Link
    - Added `DELETE /userPortalLink/{Id}` Delete a User Portal Link for the specified ID

New ZPA Endpoint - Z-Path Config Override Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#338 <https://github.com/zscaler/zscaler-sdk-python/pull/338>`_) Added the following new ZPA API Endpoints:
    - Added `GET /configOverrides/{id}` Get config-override details by configId
    - Added `GET /configOverrides` Get all config-override details
    - Added `PUT /configOverrides/{id}` Update config-override for the specified ID
    - Added `POST /configOverrides` Create config-override

1.5.9 (July 17, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

* (`#335 <https://github.com/zscaler/zscaler-sdk-python/pull/335>`_) - Fixed ZIA functions `add_role` and `update_role` in the `admin_roles` package to preserve uppercase keys in `feature_permissions` attribute as required by the API.
* (`#335 <https://github.com/zscaler/zscaler-sdk-python/pull/335>`_) - Fixed ZIA function `add_admin_user` and `update_admin_user` in the `admin_users` package to properly parse the attributes `scope_entity_ids`
* (`#335 <https://github.com/zscaler/zscaler-sdk-python/pull/335>`_) - Fixed OneAPI client context manager to properly deauthenticate Zscaler sessions when using legacy clients, ensuring staged configurations are activated upon exit.
* (`#335 <https://github.com/zscaler/zscaler-sdk-python/pull/335>`_) - Enhanced OneAPI client context manager to properly deauthenticate Zscaler sessions for both `ZIA` and `ZTW` services. The deauthentication now includes bearer tokens and uses the correct service-specific endpoints (`/zia/api/v1/authenticatedSession` for `ZIA` and `/ztw/api/v1/auth` for `ZTW`), ensuring staged configurations are activated upon context manager exit.

1.5.8 (July 11, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

* (`#327 <https://github.com/zscaler/zscaler-sdk-python/pull/327>`_) - Fixed `bulk_update` function in `shadow_it_report` package to gracefully handle `204 No Content` responses returned by the ZIA API. The function now returns an empty dictionary `{}` instead of raising an error when no response body is present, ensuring consistency with other update methods across the SDK.

1.5.7 (July 10, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

* (`#325 <https://github.com/zscaler/zscaler-sdk-python/pull/325>`_) - Fixed `oneapi_response` pagination engine to support `shadow_it_report` custom pagination parameters and prevent backwards pagination retrieval when invoking `resp.next()`.

1.5.6 (July 9, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

* (`#323 <https://github.com/zscaler/zscaler-sdk-python/pull/323>`_) - Fixed `shadow_it_report` `bulk_update` function and added examples.

1.5.5 (July 9, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

* (`#321 <https://github.com/zscaler/zscaler-sdk-python/pull/321>`_) - Added ZIA `shadow_it_report` specific pagination parameters `page_number` and `limit`. These parameters are specific to the Shadow IT endpoints.

1.5.4 (July 3, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

* (`#317 <https://github.com/zscaler/zscaler-sdk-python/pull/317>`_) - Fixed `get_pac_file` response parsing and examples in the ZIA `pac_files` package.

1.5.3 (June 25, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
------------

* (`#314 <https://github.com/zscaler/zscaler-sdk-python/pull/314>`_) - Enhanced ZIA URL Categories ``update_url_category`` function to support incremental updates via optional ``action`` parameter. Users can now perform full updates (replace all URLs) or incremental updates (add/remove specific URLs) using a single method while maintaining backward compatibility with existing specialized functions.

Bug Fixes
---------

* (`#314 <https://github.com/zscaler/zscaler-sdk-python/pull/314>`_) -

1.5.2 (June 23, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

* (`#312 <https://github.com/zscaler/zscaler-sdk-python/pull/312>`_) - Refactored ZIA Cloud Firewall Rules client to assign `state` from `enabled` directly on request body for improved clarity and maintainability.


1.5.1 (June 23, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

* (`#312 <https://github.com/zscaler/zscaler-sdk-python/pull/312>`_) - Refactored ZIA Cloud Firewall Rules client to assign `state` from `enabled` directly on request body for improved clarity and maintainability.
* (`#312 <https://github.com/zscaler/zscaler-sdk-python/pull/312>`_) - Removed `url` positional argument from `add_url_category`

1.5.0 (June 18, 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

New ZIA Endpoint - Browser Control Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#309 <https://github.com/zscaler/zscaler-sdk-python/pull/309>`_) Added the following new ZIA API Endpoints:
    - Added `GET /browserControlSettings` Retrieves the Browser Control status and the list of configured browsers in the Browser Control policy
    - Added `PUT /browserControlSettings` Updates the Browser Control settings.

New ZIA Endpoint - SaaS Security API (Casb DLP Rules)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#309 <https://github.com/zscaler/zscaler-sdk-python/pull/309>`_) Added the following new ZIA API Endpoints:
    - Added `GET /casbDlpRules` Retrieves the SaaS Security Data at Rest Scanning Data Loss Prevention (DLP) rules based on the specified rule type.
    - Added `GET /casbDlpRules/{ruleId}` Retrieves the SaaS Security Data at Rest Scanning DLP rule based on the specified ID
    - Added `GET /casbDlpRules/all` Retrieves all the SaaS Security Data at Rest Scanning DLP rules
    - Added `POST /casbDlpRules` Adds a new SaaS Security Data at Rest Scanning DLP rule
    - Added `PUT /casbDlpRules/{ruleId}` Updates the SaaS Security Data at Rest Scanning DLP rule based on the specified ID
    - Added `DELETE /casbDlpRules/{ruleId}` Deletes the SaaS Security Data at Rest Scanning DLP rule based on the specified ID

New ZIA Endpoint - SaaS Security API (Casb Malware Rules)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#309 <https://github.com/zscaler/zscaler-sdk-python/pull/309>`_) Added the following new ZIA API Endpoints:
    - Added `GET /casbMalwareRules` Retrieves the SaaS Security Data at Rest Scanning Malware Detection rules based on the specified rule type.
    - Added `GET /casbMalwareRules/{ruleId}` Retrieves the SaaS Security Data at Rest Scanning Malware Detection rule based on the specified ID
    - Added `GET /casbMalwareRules/all` Retrieves all the SaaS Security Data at Rest Scanning Malware Detection rules
    - Added `POST /casbMalwareRules` Adds a new SaaS Security Data at Rest Scanning Malware Detection rule.
    - Added `PUT /casbMalwareRules/{ruleId}` Updates the SaaS Security Data at Rest Scanning Malware Detection rule based on the specified ID
    - Added `DELETE /casbMalwareRules/{ruleId}` Deletes the SaaS Security Data at Rest Scanning Malware Detection rule based on the specified ID

New ZIA Endpoint - SaaS Security API
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#309 <https://github.com/zscaler/zscaler-sdk-python/pull/309>`_) Added the following new ZIA API Endpoints:
    - Added `GET /domainProfiles/lite` Retrieves the domain profile summary.
    - Added `GET /quarantineTombstoneTemplate/lite` Retrieves the templates for the tombstone file created when a file is quarantined
    - Added `GET /casbEmailLabel/lite` Retrieves the email labels generated for the SaaS Security API policies in a user's email account
    - Added `GET /casbTenant/{tenantId}/tags/policy` Retrieves the tags used in the policy rules associated with a tenant, based on the tenant ID.
    - Added `GET /casbTenant/lite` Retrieves information about the SaaS application tenant

Enhancements
--------------

* (`#309 <https://github.com/zscaler/zscaler-sdk-python/pull/309>`_) - Added support for rateLimit.`maxRetrySeconds` in OneAPI client config to cap retry wait duration when encountering rate-limiting (HTTP 429). Raises zscaler.RetryTooLong if exceeded (`Issue #303 <https://github.com/zscaler/zscaler-sdk-python/issues/303>`_). This enhancement addresses API limitations with the ZCC endpoints below due to daily hard limits:
  - `/downloadDevices`
  - `/downloadServiceStatus`

Bug Fixes
-----------

* (`#309 <https://github.com/zscaler/zscaler-sdk-python/pull/309>`_) - Fixed JSON serialization for the method `lookup` in the ZIA package to ensure consistency on payload processing between Legacy client path and OneAPI.
* (`#309 <https://github.com/zscaler/zscaler-sdk-python/pull/309>`_) - Fixed ZDX `devices` model to address dictionary processing.

1.4.4 (June, 5 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

New ZIA Endpoint - Virtual ZEN Clusters
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#299 <https://github.com/zscaler/zscaler-sdk-python/pull/299>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /virtualZenClusters` Retrieves a list of ZIA Virtual Service Edge clusters.
    - Added `GET /virtualZenClusters/{cluster_id}` Retrieves the Virtual Service Edge cluster based on the specified ID
    - Added `POST /virtualZenClusters` Adds a new Virtual Service Edge cluster. 
    - Added `PUT /virtualZenClusters/{cluster_id}` Updates the Virtual Service Edge cluster based on the specified ID
    - Added `DELETE /virtualZenClusters/{cluster_id}` Deletes the Virtual Service Edge cluster based on the specified ID

New ZIA Endpoint - Alert Subscription
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#299 <https://github.com/zscaler/zscaler-sdk-python/pull/299>`_) - Added the following new ZIA API Endpoints:
    - Added `DELETE /alertSubscriptions/{subscription_id}` Deletes the Alert Subscription based on the specified ID

Documentation
^^^^^^^^^^^^^^

* (`#299 <https://github.com/zscaler/zscaler-sdk-python/pull/299>`_) - Fixed and added several documentations and included examples.

1.4.3 (June, 3 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
-------------

* (`#296 <https://github.com/zscaler/zscaler-sdk-python/pull/296>`_) - Added the following new functions in the ZPA `policies` package: `add_browser_protection_rule_v2` and `update_browser_protection_rule_v2` to support `CLIENTLESS_SESSION_PROTECTION_POLICY` policy type for Browser Protection Rule configuration.
* (`#296 <https://github.com/zscaler/zscaler-sdk-python/pull/296>`_) - Added the following new `object_type` `USER_PORTAL` in the ZPA conditions template `_create_conditions_v2` to support `CLIENTLESS_SESSION_PROTECTION_POLICY` policy type for Browser Protection Rule configuration.
* (`#296 <https://github.com/zscaler/zscaler-sdk-python/pull/296>`_) - Fixed `update_segment()` behavior in all ZPA Application Segment client to ensure that port fields (`tcpPortRange`, `udpPortRange`, `tcpPortRanges`, `udpPortRanges`) are properly cleared when omitted. Previously, omitting these fields during update would leave existing port configurations intact instead of removing them.

1.4.2 (May, 29 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

* (`#294 <https://github.com/zscaler/zscaler-sdk-python/pull/294>`_) - Fixed ZIA `cloud_firewall_rules` model `nw_services` attribute
* (`#294 <https://github.com/zscaler/zscaler-sdk-python/pull/294>`_) - Fixed ZPA `cbi_certficate` pem model attribute
* (`#294 <https://github.com/zscaler/zscaler-sdk-python/pull/294>`_) - Fixed an issue where SDK logging configuration interfered with user-defined loggers. The SDK no longer overrides global logging behavior or disables logs for external modules.

1.4.1 (May, 27 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
-----------

* (`#292 <https://github.com/zscaler/zscaler-sdk-python/pull/292>`_) - Fixed ZPA `application_segment` model missing attribute `passive_health_enabled`
* (`#292 <https://github.com/zscaler/zscaler-sdk-python/pull/292>`_) - Added missing ZIA attribute `nw_services` to `reformat_params` list

1.4.0 (May, 22 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Zscaler OneAPI Support for Cloud & Branch Connector API
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_): Cloud & Branch Connector API are now supported via (`OneAPI <https://help.zscaler.com/zidentity/what-zidentity>`_) Oauth2 authentication support through (`Zidentity <https://help.zscaler.com/zidentity/what-zidentity>`_)

ZPA Application Segment Provision
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Added the following new ZPA API Endpoints:
    - Added `POST /provision` Provision a new application for a given customer by creating all related objects if necessary

ZPA Application Segment Weighted Load Balancer
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Added the following new ZPA API Endpoints:
    - Added `GET /weightedLbConfig` Get Weighted Load Balancer Config for AppSegment
    - Added `PUT /weightedLbConfig` Update Weighted Load Balancer Config for AppSegment

ZPA Policy-Set-Controller Condition - New Object Type
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Added the following new `object_types` to function `_create_conditions_v2` in the `policies` package: `CHROME_ENTERPRISE` and `CHROME_POSTURE_PROFILE`

Zscaler Client Connector (Legacy) New Rate Limiting Headers
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Enhanced `LegacyZCCClientHelper` rate limiting logic with new headers for more accurate retry-calculations.
  - `X-Rate-Limit-Retry-After-Seconds` - This header is only returned when rate limit for `/downloadDevices` and `downloadServiceStatus` is reached. 
  - The endpoint handler `/downloadDevices` and `downloadServiceStatus` has a rate limit of 3 calls per day.
  - `X-Rate-Limit-Remaining` - This header is returned for all other endpoints. ZCC endpoints called from a specific IP address are subjected to a rate limit of 100 calls per hour. See (`Zscaler Client Connector API <https://help.zscaler.com/oneapi/understanding-rate-limiting>`_)

Bug Fixes:
---------------

* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Fixed ZCC functions `remove_devices` and `force_remove_devices` to use custom decorator `zcc_param_mapper` for `os_type` attribute
* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Removed incorrect validation from ZIA `url_categories` function `add_url_category` - [Issue #284](https://github.com/zscaler/zscaler-sdk-python/issues/284)
* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Fixed ZPA `application_segment_pra` model attribute  `common_apps_dto`.
* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Fixed ZPA resources `add_privileged_credential_rule_v2`, and `update_privileged_credential_rule_v2` 
* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Fixed ZPA Application segment v2 Port formatting issue: [Issue #288](https://github.com/zscaler/zscaler-sdk-python/issues/288)
* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Added new ZPA attribute models to support `extranet` features across `server_groups` and `application_segments`
* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Added pre-check on all ZPA  `application_segment` resources to prevent port overlap configuration.
* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Added additional `CLIENT_TYPE` validation within the ZPA policy functions `add_redirection_rule_v2` and `update_redirection_rule_v2`
* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Enhanced `_create_conditions_v2` function used on ZPA Policy v2 condition block.

Internal Enhancements
-----------------------

* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Enhanced `check_response_for_error` function to parse and display API error messages more clearly.
* (`#287 <https://github.com/zscaler/zscaler-sdk-python/pull/287>`_) - Consolidated all application segment resource models into a single model shared across all Application Segment package resources.

1.3.0 (May, 12 2025)
-------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

ZPA Administrator Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#280 <https://github.com/zscaler/zscaler-sdk-python/pull/280>`_) - Added the following new ZPA API Endpoints:
    - Added `GET /administrators` Retrieves a list of administrators in a tenant. A maximum of 200 administrators are returned per request.
    - Added `GET /administrators/{admin_id}` Retrieves administrator details for a specific `{admin_id}`
    - Added `POST /administrators` Create an local administrator account
    - Added `PUT /administrators/{admin_id}` Update a local administrator account for a specific `{admin_id}`
    - Added `DELETE /administrators/{admin_id}` Delete a local administrator account for a specific `{admin_id}`

ZPA Role Controller
^^^^^^^^^^^^^^^^^^^^^^^^

* (`#280 <https://github.com/zscaler/zscaler-sdk-python/pull/280>`_) - Added the following new ZPA API Endpoints:
    - Added `GET /permissionGroups` Retrieves all the default permission groups.
    - Added `GET /roles` Retrieves a list of all configured roles in a tenant.
    - Added `GET /roles/{admin_id}` Retrieves a role details for a specific `{role_id}`
    - Added `POST /roles` Adds a new role for a tenant.
    - Added `PUT /roles/{admin_id}` Update a role for a specific `{role_id}`
    - Added `DELETE /roles/{role_id}` Delete a role for a specific `{role_id}`

ZPA Enrollment Certificate 
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#280 <https://github.com/zscaler/zscaler-sdk-python/pull/280>`_) - Added the following new ZPA API Endpoints:
    - Added `POST /enrollmentCert/csr/generate` Creates a CSR for a new enrollment Certificate
    - Added `POST /enrollmentCert/selfsigned/generate` Creates a self signed Enrollment Certificate
    - Added `POST /enrollmentCert` Creates a enrollment Certificate
    - Added `PUT /enrollmentCert/{cert_id}` Update an existing enrollment Certificate
    - Added `DELETE /enrollmentCert/{cert_id}` Delete an existing enrollment Certificate

ZPA SAML Attribute Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#280 <https://github.com/zscaler/zscaler-sdk-python/pull/280>`_) - Added the following new ZPA API Endpoints:
    - Added `POST /samlAttribute` Adds a new `SamlAttribute` for a given tenant
    - Added `PUT /samlAttribute/{attr_id}` Update an existing `SamlAttribute` for a given tenant
    - Added `DELETE /samlAttribute/{attr_id}` Delete an existing `SamlAttribute` for a given tenant

ZPA Client-Settings Controller
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* (`#280 <https://github.com/zscaler/zscaler-sdk-python/pull/280>`_) - Added the following new ZPA API Endpoints:
    - Added `GET /clientSetting` Retrieves `clientSetting` details. `ClientCertType` defaults to `CLIENT_CONNECTOR`
    - Added `POST /clientSetting` Create or update `clientSetting` for a customer. `ClientCertType` defaults to `CLIENT_CONNECTOR`
    - Added `DELETE /clientSetting` Delete an existing `clientSetting`. `ClientCertType` defaults to `CLIENT_CONNECTOR`
    - Added `GET /clientSetting/all` Retrieves all `clientSetting` details.

Bug Fixes
----------

* (`#280 <https://github.com/zscaler/zscaler-sdk-python/pull/280>`_) - Fixed `username` parameter in the ZCC `devices` model for the correct non-standard `snake_case` vs `cameCase` format.
* (`#280 <https://github.com/zscaler/zscaler-sdk-python/pull/280>`_) - Added missing `user_risk_score_levels` and `source_ip_groups` attributes to `dlp_web_rules`

1.2.4 (May, 9 2025)
-----------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------

* (`#277 <https://github.com/zscaler/zscaler-sdk-python/pull/277>`_) - Fixed documentation formatting.

1.2.3 (May, 9 2025)
-----------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------

* (`#276 <https://github.com/zscaler/zscaler-sdk-python/pull/276>`_) - Fixed ZCC `download_devices` method to support `octet-stream` header
* (`#276 <https://github.com/zscaler/zscaler-sdk-python/pull/276>`_) - Fixed ZCC `devices` model attributes and attribute edge cases.
* (`#276 <https://github.com/zscaler/zscaler-sdk-python/pull/276>`_) - Fixed missing link for resource `cloud_apps` in both `legacy` and `OneAPI` client
* (`#276 <https://github.com/zscaler/zscaler-sdk-python/pull/276>`_) - `cloud_apps` resource has been renamed to `shadow_it_report` for consistency.

1.2.2 (May, 7 2025)
-----------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fix
--------

* (`#274 <https://github.com/zscaler/zscaler-sdk-python/pull/274>`_) - Fixed ZPA pagination across several resources.
* (`#274 <https://github.com/zscaler/zscaler-sdk-python/pull/274>`_) - Fixed ZCC pagination function resources
* (`#274 <https://github.com/zscaler/zscaler-sdk-python/pull/274>`_) - Fixed ZCC Device resource models
* (`#274 <https://github.com/zscaler/zscaler-sdk-python/pull/274>`_) - Fixed debug logging activation

1.2.1 (May, 6 2025)
-----------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fix
--------

* (`#273 <https://github.com/zscaler/zscaler-sdk-python/pull/273>`_) - Fixed ZIA `bandwidth_classes` function names
* (`#273 <https://github.com/zscaler/zscaler-sdk-python/pull/273>`_) - Fixed ZIA `LegacyZIAClient` API client incorrect variable assignment.


1.2.0 (May, 5 2025)
-----------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

ZIA NAT Control Policy
^^^^^^^^^^^^^^^^^^^^^^^^

(`#270 <https://github.com/zscaler/zscaler-sdk-python/pull/270>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /dnatRules` Retrieves a list of all configured and predefined DNAT Control policies.
    - Added `GET /dnatRules/{rule_id}` Retrieves the DNAT Control policy rule information based on the specified ID
    - Added `POST /dnatRules` Adds a new DNAT Control policy rule. 
    - Added `PUT /dnatRules/{rule_id}` Updates the DNAT Control policy rule information based on the specified ID
    - Added `DELETE /dnatRules/{rule_id}` Deletes the DNAT Control policy rule information based on the specified ID

ZIA NSS Servers
^^^^^^^^^^^^^^^^^^

(`#270 <https://github.com/zscaler/zscaler-sdk-python/pull/270>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /nssServers` Retrieves a list of registered NSS servers.
    - Added `GET /nssServers/{nss_id}` Retrieves the registered NSS server based on the specified ID
    - Added `POST /nssServers` Adds a new NSS server.
    - Added `PUT /nssServers/{nss_id}` Updates an NSS server based on the specified ID
    - Added `DELETE /nssServers/{nss_id}` Deletes an NSS server based on the specified ID

Enhancements
^^^^^^^^^^^^^^
(`#270 <https://github.com/zscaler/zscaler-sdk-python/pull/270>`_) - Enhanced exceptions handling for clarity during configuration or API errors.
(`#270 <https://github.com/zscaler/zscaler-sdk-python/pull/270>`_) - Enhanced retry mechanism to include `408`, `409` status codes.
(`#270 <https://github.com/zscaler/zscaler-sdk-python/pull/270>`_) - Improved SDK logging behavior to prevent interference with user-defined loggers. Added example for custom logging setup.

1.1.0 (April, 28 2025)
-----------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

ZIA Password Expiry Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /passwordExpiry/settings` Retrieves the password expiration information for all the admins
    - Added `PUT /passwordExpiry/settings` Updates the password expiration information for all the admins.

ZIA Alerts
^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /alertSubscriptions` Retrieves a list of all alert subscriptions
    - Added `GET /alertSubscriptions/{subscription_id}` Retrieves the alert subscription information based on the specified ID
    - Added `POST /alertSubscriptions` Adds a new alert subscription.
    - Added `PUT /alertSubscriptions/{subscription_id}` Updates an existing alert subscription based on the specified ID

ZIA Bandwidth Classes
^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /bandwidthClasses` Retrieves a list of bandwidth classes for an organization.
    - Added `GET /bandwidthClasses/lite` Retrieves a list of bandwidth classes for an organization
    - Added `GET /bandwidthClasses/{class_id}` Retrieves the alert subscription information based on the specified ID
    - Added `POST /bandwidthClasses` Adds a new bandwidth class.
    - Added `PUT /bandwidthClasses/{class_id}` Updates a bandwidth class based on the specified ID
    - Added `DELETE /bandwidthClasses/{class_id}` Deletes a bandwidth class based on the specified ID

ZIA Bandwidth Control Rules
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /bandwidthControlRules` Retrieves all the rules in the Bandwidth Control policy.
    - Added `GET /bandwidthControlRules/lite` Retrieves all the rules in the Bandwidth Control policy
    - Added `GET /bandwidthControlRules/{rule_id}` Retrieves the Bandwidth Control policy rule based on the specified ID
    - Added `POST /bandwidthControlRules` Adds a new Bandwidth Control policy rule.
    - Added `PUT /bandwidthControlRules/{rule_id}` Updates the Bandwidth Control policy rule based on the specified ID
    - Added `DELETE /bandwidthControlRules/{rule_id}` Deletes a Bandwidth Control policy rule based on the specified ID

ZIA Risk Profiles
^^^^^^^^^^^^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /riskProfiles` Retrieves the cloud application risk profile.
    - Added `GET /riskProfiles/lite` Retrieves the cloud application risk profile
    - Added `GET /riskProfiles/{profile_id}` Retrieves the cloud application risk profile based on the specified ID
    - Added `POST /riskProfiles` Adds a new cloud application risk profile. 
    - Added `PUT /riskProfiles/{profile_id}` Updates the cloud application risk profile based on the specified ID
    - Added `DELETE /riskProfiles/{profile_id}` Deletes the cloud application risk profile based on the specified ID

ZIA Cloud Application Instances
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /cloudApplicationInstances` Retrieves the list of cloud application instances configured in the ZIA Admin Portal.
    - Added `GET /cloudApplicationInstances/{instance_id}` Retrieves information about a cloud application instance based on the specified ID
    - Added `POST /cloudApplicationInstances` Add a new cloud application instance. 
    - Added `PUT /cloudApplicationInstances/{instance_id}` Updates information about a cloud application instance based on the specified ID
    - Added `DELETE /cloudApplicationInstances/{instance_id}` Deletes a cloud application instance based on the specified ID

ZIA Cloud Application Instances
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /cloudApplicationInstances` Retrieves the list of cloud application instances configured in the ZIA Admin Portal
    - Added `GET /cloudApplicationInstances/{instance_id}` Retrieves information about a cloud application instance based on the specified ID
    - Added `POST /cloudApplicationInstances` Add a new cloud application instance
    - Added `PUT /cloudApplicationInstances/{instance_id}` Updates information about a cloud application instance based on the specified ID
    - Added `DELETE /cloudApplicationInstances/{instance_id}` Deletes a cloud application instance based on the specified ID

ZIA Tenancy Restriction Profile
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /tenancyRestrictionProfile` Retrieves all the restricted tenant profiles
    - Added `GET /tenancyRestrictionProfile/{profile_id}` Retrieves the restricted tenant profile based on the specified ID
    - Added `POST /tenancyRestrictionProfile` Creates restricted tenant profiles
    - Added `PUT /tenancyRestrictionProfile/{profile_id}` Updates the restricted tenant profile based on the specified ID
    - Added `DELETE /tenancyRestrictionProfile/{profile_id}` Deletes the restricted tenant profile based on the specified ID
    - Added `GET /tenancyRestrictionProfile/app-item-count/{app_type}/{item_type}` Retrieves the item count of the specified item type for a given application, excluding any specified profile

ZIA DNS Gateway
^^^^^^^^^^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /dnsGateways` Retrieves a list of DNS Gateways
    - Added `GET /dnsGateways/lite` Retrieves a list of DNS Gateways
    - Added `GET /dnsGateways/{gateway_id}` Retrieves the DNS Gateway based on the specified ID
    - Added `POST /dnsGateways` Adds a new DNS Gateway
    - Added `PUT /dnsGateways/{gateway_id}` Updates the DNS Gateway based on the specified ID
    - Added `DELETE /dnsGateways/{gateway_id}` Deletes a DNS Gateway based on the specified ID

ZIA Proxies
^^^^^^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /proxies` Retrieves a list of all proxies configured for third-party proxy services.
    - Added `GET /proxies/lite` Retrieves a list of all proxies configured for third-party proxy services
    - Added `GET /proxies/{proxy_id}` Retrieves the proxy information based on the specified ID
    - Added `POST /proxies` Adds a new proxy for a third-party proxy service
    - Added `PUT /proxies/{proxy_id}` Updates an existing proxy based on the specified ID
    - Added `DELETE /proxies/{proxy_id}` Deletes an existing proxy based on the specified ID
    - Added `DELETE /dedicatedIPGateways/lite` Retrieves a list of dedicated IP gateways

ZIA FTP Settings
^^^^^^^^^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /ftpSettings` Retrieves the FTP Control status and the list of URL categories for which FTP is allowed.
    - Added `PUT /ftpSettings` Updates the FTP Control settings

ZIA Mobile Malware Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /mobileAdvanceThreatSettings` Retrieves all the rules in the Mobile Malware Protection policy
    - Added `PUT /mobileAdvanceThreatSettings` Updates the Mobile Malware Protection rule information

ZIA Mobile Malware Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /configAudit` Retrieves the System Audit Report.
    - Added `GET /configAudit/ipVisibility` Retrieves the IP visibility audit report
    - Added `GET /configAudit/pacFile` Retrieves the PAC file audit report

**Note**: This endpoint is accessible via Zscaler OneAPI only

ZIA Time Intervals
^^^^^^^^^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /timeIntervals` Retrieves the System Audit Report
    - Added `GET /timeIntervals/{interval_id}` Retrieves the configured time interval based on the specified ID
    - Added `POST /timeIntervals/{interval_id}` Adds a new time interval
    - Added `PUT /timeIntervals/{interval_id}` Updates the time interval based on the specified ID
    - Added `DELETE /timeIntervals/{interval_id}` Deletes a time interval based on the specified ID

ZIA Data Center Exclusions
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#267 <https://github.com/zscaler/zscaler-sdk-python/pull/267>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /dcExclusions` Retrieves the list of Zscaler data centers (DCs) that are currently excluded from service to your organization based on configured exclusions in the ZIA Admin Portal
    - Added `POST /dcExclusions/{dc_id}` Adds a data center (DC) exclusion to disable the tunnels terminating at a virtual IP address of a Zscaler DC
    - Added `PUT /dcExclusions/{dc_id}` Updates a Zscaler data center (DC) exclusion configuration based on the specified ID.
    - Added `DELETE /dcExclusions/{dc_id}` Deletes a Zscaler data center (DC) exclusion configuration based on the specified ID. 
    - Added `GET /datacenters` Retrieves the list of Zscaler data centers (DCs) that can be excluded from service to your organization

1.0.3 (April, 22 2025) - BREAKING CHANGES
-----------------------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**


Zscaler OneAPI Support
-----------------------

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_): Added support for (`OneAPI <https://help.zscaler.com/zidentity/what-zidentity>`_) Oauth2 authentication support through (`Zidentity <https://help.zscaler.com/zidentity/what-zidentity>`_)

**NOTES**
  - Starting at v1.0.0 version this SDK provides dual API client functionality and is backwards compatible with the legacy Zscaler API framework.
  - The new OneAPI framework is compatible only with the following products `ZCC/ZIA/ZPA`.
  - The following products `ZTW` - Cloud Connector and `ZDX` and Zscaler Digital Experience, authentication methods remain unnaffected.
  - The package `ZCON` (Zscaler Cloud and Branch Connector) has been renamed to `ZTW`
  - The following products `ZWA` - Zscaler Workflow Automation authentication methods remain unnaffected.

Refer to the (`README <hhttps://github.com/zscaler/zscaler-sdk-python/blob/master/README.md>`_) page for details on client instantiation, and authentication requirements on each individual product.

**WARNING**: Attention Government customers. OneAPI and Zidentity is not currently supported for the following ZIA clouds: `zscalergov` and `zscalerten` or ZPA `GOV`, and `GOVUS`. 
See the Zscaler Legacy API Framework section in the (`README Docs <https://zscaler-sdk-python.readthedocs.io/en/latest/index.html>`_) for more information on how authenticate to these environments using the built-in Legacy API method.

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_): All API clients now support Config Setter object `ZCC/ZTW/ZDX/ZIA/ZPA/ZWA`

ZCC New Endpoints
^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZCC API Endpoints:
  - Added `GET /downloadServiceStatus` to download service status for all devices.
  - Added `GET /getDeviceCleanupInfo` to retrieve device cleanup information.
  - Added `PUT /setDeviceCleanupInfo` to cleanup device information.
  - Added `GET /getDeviceDetails` to retrieve device detailed information.
  - Added `GET /getAdminUsers` to retrieve mobile portal admin user.
  - Added `PUT /editAdminUser` to update mobile portal admin user.
  - Added `GET /getAdminUsersSyncInfo` to retrieve mobile portal admin user sync information.
  - Added `POST /syncZiaZdxAdminUsers` to retrieve mobile portal admin users ZIA and ZDX sync information.
  - Added `POST /syncZpaAdminUsers` to retrieve mobile portal admin users ZPA sync information.
  - Added `GET /getAdminRoles` to retrieve mobile portal admin roles.
  - Added `GET /getCompanyInfo` to retrieve company information.
  - Added `GET /getZdxGroupEntitlements` to retrieve ZDX Group entitlement enablement.
  - Added `PUT /updateZdxGroupEntitlement` to retrieve ZDX Group entitlement enablement.
  - Added `GET /updateZpaGroupEntitlement` to retrieve ZPA Group entitlement enablement.
  - Added `GET /web/policy/listByCompany` to retrieve Web Policy By Company ID.
  - Added `PUT /web/policy/activate` to activate mobile portal web policy
  - Added `PUT /web/policy/edit` to update mobile portal web policy
  - Added `DELETE /web/policy/{policyId}/delete` to delete mobile portal web policy.
  - Added `GET /webAppService/listByCompany` to retrieve Web App Service information By Company ID.
  - Added `GET /webFailOpenPolicy/listByCompany` to retrieve web Fail Open Policy information By Company ID.
  - Added `PUT /webFailOpenPolicy/edit` to update mobile portal web Fail Open Policy.
  - Added `GET /webForwardingProfile/listByCompany` to retrieve Web Forwarding Profile information By Company ID.
  - Added `POST /webForwardingProfile/edit` to create a Web Forwarding Profile.
  - Added `DELETE /webForwardingProfile/{profileId}/delete` to delete Web Forwarding Profile.
  - Added `GET /webTrustedNetwork/listByCompany` to retrieve multiple Web Trusted Network information By Company ID.
  - Added `POST /webTrustedNetwork/edit` to create Web Trusted Network resource.
  - Added `PUT /webTrustedNetwork/edit` to update Web Trusted Network resource.
  - Added `DELETE /webTrustedNetwork/{networkId}/delete` to delete Web Trusted Network resource.
  - Added `GET /getWebPrivacyInfo` to retrieve Web Privacy Info.
  - Added `GET /setWebPrivacyInfo` to update Web Privacy Info.

ZIA Sandbox Submission - BREAKING CHANGES
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Authentication to Zscaler Sandbox now use the following attributes during client instantiation.
 - `sandboxToken` - Can also be sourced from the `ZSCALER_SANDBOX_TOKEN` environment variable.
 - `sandboxCloud` - Can also be sourced from the `ZSCALER_SANDBOX_CLOUD` environment variable.

**NOTE** The previous `ZIA_SANDBOX_TOKEN` has been deprecated.

ZIA Sandbox Rules
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /sandboxRules` to retrieve the list of all Sandbox policy rules.
  - Added `GET /sandboxRules/{ruleId}` to retrieve the Sandbox policy rule information based on the specified ID.
  - Added `POST /sandboxRules` to add a Sandbox policy rule.
  - Added `PUT /sandboxRules/{ruleId}` to update the Sandbox policy rule configuration for the specified ID.
  - Added `DELETE /sandboxRules/{ruleId}` to delete the Sandbox policy rule based on the specified ID.

ZIA DNS Control Rules
^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallDnsRules` to retrieve the list of all DNS Control policy rules.
  - Added `GET /firewallDnsRules/{ruleId}` to retrieve the DNS Control policy rule information based on the specified ID.
  - Added `POST /firewallDnsRules` to add a DNS Control policy rules.
  - Added `PUT /firewallDnsRules/{ruleId}` to update the DNS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallDnsRules/{ruleId}` to delete the DNS Control policy rule based on the specified ID.

ZIA IPS Control Rules
^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallIpsRules` to retrieve the list of all IPS Control policy rules.
  - Added `GET /firewallIpsRules/{ruleId}` to retrieve the IPS Control policy rule information based on the specified ID.
  - Added `POST /firewallIpsRules` to add a IPS Control policy rule.
  - Added `PUT /firewallIpsRules/{ruleId}` to update the IPS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallIpsRules/{ruleId}` to delete the IPS Control policy rule based on the specified ID.

ZIA File Type Control Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /fileTypeRules` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/lite` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/{ruleId}` to retrieve the File Type Control policy rule information based on the specified ID.
  - Added `POST /fileTypeRules` to add a File Type Control policy rule.
  - Added `PUT /fileTypeRules/{ruleId}` to update the File Type Control policy rule configuration for the specified ID.
  - Added `DELETE /fileTypeRules/{ruleId}` to delete the File Type Control policy rule based on the specified ID.

ZIA Forwarding Control Policy - Proxy Gateways
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /proxyGateways` to retrieve the proxy gateway information.
  - Added `GET /proxyGateways/lite` to retrieve the name and ID of the proxy.

ZIA Cloud Nanolog Streaming Service (NSS)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /nssFeeds` to retrieve the cloud NSS feeds.
  - Added `GET /nssFeeds/{feedId}` to retrieve information about cloud NSS feed based on the specified ID.
  - Added `POST /nssFeeds` to add a new cloud NSS feed.
  - Added `PUT /nssFeeds/{feedId}` to update cloud NSS feed configuration based on the specified ID.
  - Added `DELETE /nssFeeds/{feedId}` to delete cloud NSS feed configuration based on the specified ID.
  - Added `GET /nssFeeds/feedOutputDefaults` to retrieve the default cloud NSS feed output format for different log types.
  - Added `GET /nssFeeds/testConnectivity/{feedId}` to test the connectivity of cloud NSS feed based on the specified ID
  - Added `POST /nssFeeds/validateFeedFormat` to validates the cloud NSS feed format and returns the validation result

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/advancedThreatSettings` to retrieve the advanced threat configuration settings.
  - Added `PUT /cyberThreatProtection/advancedThreatSettings` to update the advanced threat configuration settings.
  - Added `GET /cyberThreatProtection/maliciousUrls` to retrieve the malicious URLs added to the denylist in the Advanced Threat Protection (ATP) policy
  - Added `PUT /cyberThreatProtection/maliciousUrls` to updates the malicious URLs added to the denylist in ATP policy
  - Added `GET /cyberThreatProtection/securityExceptions` to retrieves information about the security exceptions configured for the ATP policy
  - Added `PUT /cyberThreatProtection/securityExceptions` to update security exceptions for the ATP policy

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/atpMalwareInspection` to retrieve the traffic inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareInspection` to update the traffic inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/atpMalwareProtocols` to retrieve the protocol inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareProtocols` to update the protocol inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/malwareSettings` to retrieve the malware protection policy configuration details
  - Added `PUT /cyberThreatProtection/malwareSettings` to update the malware protection policy configuration details.
  - Added `GET /cyberThreatProtection/malwarePolicy` to retrieve information about the security exceptions configured for the Malware Protection policy
  - Added `PUT /cyberThreatProtection/malwarePolicy` to update security exceptions for the Malware Protection policy.

ZIA URL & Cloud App Control Policy Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedUrlFilterAndCloudAppSettings` to retrieve information about URL and Cloud App Control advanced policy settings
  - Added `PUT /advancedUrlFilterAndCloudAppSettings` to update the URL and Cloud App Control advanced policy settings

ZIA Authentication Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /authSettings` to retrieve the organization's default authentication settings information, including authentication profile and Kerberos authentication information.
  - Added `GET /authSettings/lite` to retrieve organization's default authentication settings information.
  - Added `PUT /authSettings` to update the organization's default authentication settings information.

ZIA Advanced Settings
^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedSettings` to retrieve information about the advanced settings.
  - Added `PUT /advancedSettings` to update the advanced settings configuration.

ZIA Cloud Applications
^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cloudApplications/policy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the DLP rules, Cloud App Control rules, Advanced Settings, Bandwidth Classes, and File Type Control rules.
  - Added `GET /cloudApplications/sslPolicy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the SSL Inspection rules.

ZIA Shadow IT Report
^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
- Added `PUT /cloudApplications/bulkUpdate` To Update application status and tag information for predefined or custom cloud applications based on the IDs specified
- Added `GET /cloudApplications/lite` Gets the list of predefined and custom cloud applications
- Added `GET /customTags` Gets the list of custom tags available to assign to cloud applications
- Added `POST /shadowIT/applications/export` Export the Shadow IT Report (in CSV format) for the cloud applications recognized by Zscaler based on their usage in your organization.
- Added `POST /shadowIT/applications/{entity}/exportCsv` Export the Shadow IT Report (in CSV format) for the list of users or known locations identified with using the cloud applications specified in the request.

ZIA Remote Assistance Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /remoteAssistance` to retrieve information about the Remote Assistance option.
  - Added `PUT /remoteAssistance` to update information about the Remote Assistance option. Using this option, you can allow Zscaler Support to access your organization's ZIA Admin Portal for a specified time period to troubleshoot issues.

ZIA Organization Details
^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /orgInformation` to retrieve detailed organization information, including headquarter location, geolocation, address, and contact details.
  - Added `GET /orgInformation/lite` to retrieve minimal organization information.
  - Added `GET /subscriptions` to retrieve information about the list of subscriptions enabled for your tenant. Subscriptions define the various features and levels of functionality that are available to your organization.

ZIA End User Notification
^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /eun` to retrieve information browser-based end user notification (EUN) configuration details.
  - Added `PUT /eun` to update the browser-based end user notification (EUN) configuration details.

ZIA Admin Audit Logs
^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /auditlogEntryReport` to retrieve the status of a request for an audit log report.
  - Added `POST /auditlogEntryReport` to create an audit log report for the specified time period and saves it as a CSV file.
  - Added `DELETE /auditlogEntryReport` to cancel the request to create an audit log report.
  - Added `GET /auditlogEntryReport/download` to download the most recently created audit log report.

ZIA Extranets
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /extranet` to retrieve the list of extranets configured for the organization
  - Added `GET /extranet/lite` Retrieves the name-ID pairs of all extranets configured for an organization
  - Added `GET /extranet/{Id}` Retrieves information about an extranet based on the specified ID.
  - Added `POST /extranet` Adds a new extranet for the organization.
  - Added `PUT /extranet/{Id}` Updates an extranet based on the specified ID
  - Added `DELETE /extranet/{Id}` Deletes an extranet based on the specified ID

ZIA IOT Endpoint
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA IOT API Endpoints:
  - Added `GET /iotDiscovery/deviceTypes` Retrieve the mapping between device type universally unique identifier (UUID) values and the device type names for all the device types supported by the Zscaler AI/ML.
  - Added `GET /iotDiscovery/categories` Retrieve the mapping between the device category universally unique identifier (UUID) values and the category names for all the device categories supported by the Zscaler AI/ML. The parent of device category is device type.
  - Added `GET /iotDiscovery/classifications` Retrieve the mapping between the device classification universally unique identifier (UUID) values and the classification names for all the device classifications supported by Zscaler AI/ML. The parent of device classification is device category.
  - Added `GET /iotDiscovery/deviceList` Retrieve a list of discovered devices with the following key contexts, IP address, location, ML auto-label, classification, category, and type.

ZIA 3rd-Party App Governance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /apps/app` to search the 3rd-Party App Governance App Catalog by either app ID or URL.
  - Added `POST /apps/app` to submis an app for analysis in the 3rd-Party App Governance Sandbox.
  - Added `GET /apps/search` to search for an app by name. Any app whose name contains the search term (appName) is returned.
  - Added `GET /app_views/list` to retrieve the list of custom views that you have configured in the 3rd-Party App Governance.
  - Added `GET /app_views/{appViewId}/apps` to retrieves all assets (i.e., apps) that are related to a specified argument (i.e., custom view).

ZIA Admin Role Endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /adminRoles/{roleId}` Retrieves the admin role based on the specified ID
    - Added `GET /adminRoles/lite` Retrieves a name and ID dictionary of all admin roles. The list only includes the name and ID for all admin roles.
    - Added `POST /adminRoles` Adds an admin role.
    - Added `PUT /adminRoles/{roleId}` Updates the admin role based on the specified ID.
    - Added `DELETE /adminRoles/{roleId}` Deletes the admin role based on the specified ID.

ZPA Credential Pool (New)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added new ZPA endpoint:
  - Added `GET /credential-pool` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}/credential` Given Privileged credential pool id gets mapped privileged credential info
  - Added `POST /credential-pool` Adds a new privileged credential pool for the specified customer.
  - Added `PUT /credential-pool/{id}` Updates the existing credential pool for the specified customer.
  - Added `DELETE /credential-pool/{id}` Updates the existing credential pool for the specified customer.

ZWA - Zscaler Workflow Automation (NEW)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added new ZWA endpoint:
  - Added `GET /dlp/v1/incidents/transactions/{transactionId}` Gets the list of all DLP incidents associated with the transaction ID
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}` Gets the DLP incident details based on the incident ID.
  - Added `DELETE /dlp/v1/incidents/{dlpIncidentId}` Deletes the DLP incident for the specified incident ID.
  - Added `GET /dlp/v1/incidents{dlpIncidentId}/change-history` Gets the details of updates made to an incident based on the given ID and timeline.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/tickets` Gets the information of the ticket generated for the incident. For example, ticket type, ticket ID, ticket status, etc.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/incident-groups/search` Filters a list of DLP incident groups to which the specified incident ID belongs.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/close` Updates the status of the incident to resolved and closes the incident with a resolution label and a resolution code.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/notes` Adds notes to the incident during updates or status changes.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/labels` Assign lables (a label name and it's associated value) to DLP incidents.
  - Added `POST /dlp/v1/incidents/search` Filters DLP incidents based on the given time range and the field values.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/triggers` Downloads the actual data that triggered the incident.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/evidence` Gets the evidence URL of the incident.

Cloud & Branch Connector - OneAPI Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Cloud & Branch Connector package is now compatible with OneAPI and Legacy API framework. Please refer to README for details.
(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Cloud & Branch Connector package has been renamed from `zcon` to `ztw`

ZTW Policy Management
^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ecRules/ecRdr` Retrieves the list of traffic forwarding rules.
    - Added `PUT /ecRules/ecRdr/{ruleId}` Updates a traffic forwarding rule configuration based on the specified ID.
    - Added `POST /ecRules/ecRdr` Creates a new traffic forwarding rule.
    - Added `GET /ecRules/ecRdr/count` Retrieves the count of traffic forwarding rules available in the Cloud & Branch Connector Admin Portal.

ZTW Policy Resources
^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ipSourceGroups` Retrieves the list of source IP groups.
    - Added `GET /ipSourceGroups/lite` Retrieves the list of source IP groups. This request retrieves basic information about the source IP groups, such as name and ID. For extensive details, use the GET /ipSourceGroups request.
    - Added `POST /ipSourceGroups` Adds a new custom source IP group.
    - Added `DELETE /ipSourceGroups/{ipGroupId}` Deletes a source IP group based on the specified ID.
    - Added `GET /ipDestinationGroups` Retrieves the list of destination IP groups.
    - Added `GET /ipDestinationGroups/lite` Retrieves the list of destination IP groups. This request retrieves basic information about the destination IP groups, ID, name, and type. For extensive details, use the GET /ipDestinationGroups request.
    - Added `POST /ipDestinationGroups` Adds a new custom destination IP group.
    - Added `DELETE /ipDestinationGroups/{ipGroupId}` Deletes the destination IP group based on the specified ID. Default destination groups that are automatically created cannot be deleted.
    - Added `GET /ipGroups` Retrieves the list of IP pools.
    - Added `GET /ipGroups/lite` Retrieves the list of IP pools. This request retrieves basic information about the IP pools, such as name and ID. For extensive details, use the GET /ipGroups request.
    - Added `POST /ipGroups` Adds a new custom IP pool.
    - Added `DELETE /ipGroups/{ipGroupId}` Deletes an IP pool based on the specified ID.
    - Added `GET /networkServices` Retrieves the list of all network services. The search parameters find matching values within the name or description attributes.
    - Added `POST /networkServices` Creates a new network service.
    - Added `PUT /networkServices/{serviceId}` Updates the network service information for the specified service ID.
    - Added `DELETE /networkServices/{serviceId}` Deletes the network service for the specified ID.
    - Added `GET /networkServicesGroups` Retrieves the list of network service groups.
    - Added `GET /zpaResources/applicationSegments` Retrieves the list of ZPA application segments that can be configured in traffic forwarding rule criteria.

1.0.1 (April, 22 2025) - BREAKING CHANGES
-----------------------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**


Zscaler OneAPI Support
-----------------------

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_): Added support for (`OneAPI <https://help.zscaler.com/zidentity/what-zidentity>`_) Oauth2 authentication support through (`Zidentity <https://help.zscaler.com/zidentity/what-zidentity>`_)

**NOTES**
  - Starting at v1.0.0 version this SDK provides dual API client functionality and is backwards compatible with the legacy Zscaler API framework.
  - The new OneAPI framework is compatible only with the following products `ZCC/ZIA/ZPA`.
  - The following products `ZTW` - Cloud Connector and `ZDX` and Zscaler Digital Experience, authentication methods remain unnaffected.
  - The package `ZCON` (Zscaler Cloud and Branch Connector) has been renamed to `ZTW`
  - The following products `ZWA` - Zscaler Workflow Automation authentication methods remain unnaffected.

Refer to the (`README <hhttps://github.com/zscaler/zscaler-sdk-python/blob/master/README.md>`_) page for details on client instantiation, and authentication requirements on each individual product.

**WARNING**: Attention Government customers. OneAPI and Zidentity is not currently supported for the following ZIA clouds: `zscalergov` and `zscalerten` or ZPA `GOV`, and `GOVUS`. 
See the Zscaler Legacy API Framework section in the (`README Docs <https://zscaler-sdk-python.readthedocs.io/en/latest/index.html>`_) for more information on how authenticate to these environments using the built-in Legacy API method.

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_): All API clients now support Config Setter object `ZCC/ZTW/ZDX/ZIA/ZPA/ZWA`

ZCC New Endpoints
^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZCC API Endpoints:
  - Added `GET /downloadServiceStatus` to download service status for all devices.
  - Added `GET /getDeviceCleanupInfo` to retrieve device cleanup information.
  - Added `PUT /setDeviceCleanupInfo` to cleanup device information.
  - Added `GET /getDeviceDetails` to retrieve device detailed information.
  - Added `GET /getAdminUsers` to retrieve mobile portal admin user.
  - Added `PUT /editAdminUser` to update mobile portal admin user.
  - Added `GET /getAdminUsersSyncInfo` to retrieve mobile portal admin user sync information.
  - Added `POST /syncZiaZdxAdminUsers` to retrieve mobile portal admin users ZIA and ZDX sync information.
  - Added `POST /syncZpaAdminUsers` to retrieve mobile portal admin users ZPA sync information.
  - Added `GET /getAdminRoles` to retrieve mobile portal admin roles.
  - Added `GET /getCompanyInfo` to retrieve company information.
  - Added `GET /getZdxGroupEntitlements` to retrieve ZDX Group entitlement enablement.
  - Added `PUT /updateZdxGroupEntitlement` to retrieve ZDX Group entitlement enablement.
  - Added `GET /updateZpaGroupEntitlement` to retrieve ZPA Group entitlement enablement.
  - Added `GET /web/policy/listByCompany` to retrieve Web Policy By Company ID.
  - Added `PUT /web/policy/activate` to activate mobile portal web policy
  - Added `PUT /web/policy/edit` to update mobile portal web policy
  - Added `DELETE /web/policy/{policyId}/delete` to delete mobile portal web policy.
  - Added `GET /webAppService/listByCompany` to retrieve Web App Service information By Company ID.
  - Added `GET /webFailOpenPolicy/listByCompany` to retrieve web Fail Open Policy information By Company ID.
  - Added `PUT /webFailOpenPolicy/edit` to update mobile portal web Fail Open Policy.
  - Added `GET /webForwardingProfile/listByCompany` to retrieve Web Forwarding Profile information By Company ID.
  - Added `POST /webForwardingProfile/edit` to create a Web Forwarding Profile.
  - Added `DELETE /webForwardingProfile/{profileId}/delete` to delete Web Forwarding Profile.
  - Added `GET /webTrustedNetwork/listByCompany` to retrieve multiple Web Trusted Network information By Company ID.
  - Added `POST /webTrustedNetwork/edit` to create Web Trusted Network resource.
  - Added `PUT /webTrustedNetwork/edit` to update Web Trusted Network resource.
  - Added `DELETE /webTrustedNetwork/{networkId}/delete` to delete Web Trusted Network resource.
  - Added `GET /getWebPrivacyInfo` to retrieve Web Privacy Info.
  - Added `GET /setWebPrivacyInfo` to update Web Privacy Info.

ZIA Sandbox Submission - BREAKING CHANGES
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Authentication to Zscaler Sandbox now use the following attributes during client instantiation.
 - `sandboxToken` - Can also be sourced from the `ZSCALER_SANDBOX_TOKEN` environment variable.
 - `sandboxCloud` - Can also be sourced from the `ZSCALER_SANDBOX_CLOUD` environment variable.

**NOTE** The previous `ZIA_SANDBOX_TOKEN` has been deprecated.

ZIA Sandbox Rules
^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /sandboxRules` to retrieve the list of all Sandbox policy rules.
  - Added `GET /sandboxRules/{ruleId}` to retrieve the Sandbox policy rule information based on the specified ID.
  - Added `POST /sandboxRules` to add a Sandbox policy rule.
  - Added `PUT /sandboxRules/{ruleId}` to update the Sandbox policy rule configuration for the specified ID.
  - Added `DELETE /sandboxRules/{ruleId}` to delete the Sandbox policy rule based on the specified ID.

ZIA DNS Control Rules
^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallDnsRules` to retrieve the list of all DNS Control policy rules.
  - Added `GET /firewallDnsRules/{ruleId}` to retrieve the DNS Control policy rule information based on the specified ID.
  - Added `POST /firewallDnsRules` to add a DNS Control policy rules.
  - Added `PUT /firewallDnsRules/{ruleId}` to update the DNS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallDnsRules/{ruleId}` to delete the DNS Control policy rule based on the specified ID.

ZIA IPS Control Rules
^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallIpsRules` to retrieve the list of all IPS Control policy rules.
  - Added `GET /firewallIpsRules/{ruleId}` to retrieve the IPS Control policy rule information based on the specified ID.
  - Added `POST /firewallIpsRules` to add a IPS Control policy rule.
  - Added `PUT /firewallIpsRules/{ruleId}` to update the IPS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallIpsRules/{ruleId}` to delete the IPS Control policy rule based on the specified ID.

ZIA File Type Control Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /fileTypeRules` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/lite` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/{ruleId}` to retrieve the File Type Control policy rule information based on the specified ID.
  - Added `POST /fileTypeRules` to add a File Type Control policy rule.
  - Added `PUT /fileTypeRules/{ruleId}` to update the File Type Control policy rule configuration for the specified ID.
  - Added `DELETE /fileTypeRules/{ruleId}` to delete the File Type Control policy rule based on the specified ID.

ZIA Forwarding Control Policy - Proxy Gateways
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /proxyGateways` to retrieve the proxy gateway information.
  - Added `GET /proxyGateways/lite` to retrieve the name and ID of the proxy.

ZIA Cloud Nanolog Streaming Service (NSS)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /nssFeeds` to retrieve the cloud NSS feeds.
  - Added `GET /nssFeeds/{feedId}` to retrieve information about cloud NSS feed based on the specified ID.
  - Added `POST /nssFeeds` to add a new cloud NSS feed.
  - Added `PUT /nssFeeds/{feedId}` to update cloud NSS feed configuration based on the specified ID.
  - Added `DELETE /nssFeeds/{feedId}` to delete cloud NSS feed configuration based on the specified ID.
  - Added `GET /nssFeeds/feedOutputDefaults` to retrieve the default cloud NSS feed output format for different log types.
  - Added `GET /nssFeeds/testConnectivity/{feedId}` to test the connectivity of cloud NSS feed based on the specified ID
  - Added `POST /nssFeeds/validateFeedFormat` to validates the cloud NSS feed format and returns the validation result

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/advancedThreatSettings` to retrieve the advanced threat configuration settings.
  - Added `PUT /cyberThreatProtection/advancedThreatSettings` to update the advanced threat configuration settings.
  - Added `GET /cyberThreatProtection/maliciousUrls` to retrieve the malicious URLs added to the denylist in the Advanced Threat Protection (ATP) policy
  - Added `PUT /cyberThreatProtection/maliciousUrls` to updates the malicious URLs added to the denylist in ATP policy
  - Added `GET /cyberThreatProtection/securityExceptions` to retrieves information about the security exceptions configured for the ATP policy
  - Added `PUT /cyberThreatProtection/securityExceptions` to update security exceptions for the ATP policy

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/atpMalwareInspection` to retrieve the traffic inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareInspection` to update the traffic inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/atpMalwareProtocols` to retrieve the protocol inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareProtocols` to update the protocol inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/malwareSettings` to retrieve the malware protection policy configuration details
  - Added `PUT /cyberThreatProtection/malwareSettings` to update the malware protection policy configuration details.
  - Added `GET /cyberThreatProtection/malwarePolicy` to retrieve information about the security exceptions configured for the Malware Protection policy
  - Added `PUT /cyberThreatProtection/malwarePolicy` to update security exceptions for the Malware Protection policy.

ZIA URL & Cloud App Control Policy Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedUrlFilterAndCloudAppSettings` to retrieve information about URL and Cloud App Control advanced policy settings
  - Added `PUT /advancedUrlFilterAndCloudAppSettings` to update the URL and Cloud App Control advanced policy settings

ZIA Authentication Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /authSettings` to retrieve the organization's default authentication settings information, including authentication profile and Kerberos authentication information.
  - Added `GET /authSettings/lite` to retrieve organization's default authentication settings information.
  - Added `PUT /authSettings` to update the organization's default authentication settings information.

ZIA Advanced Settings
^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedSettings` to retrieve information about the advanced settings.
  - Added `PUT /advancedSettings` to update the advanced settings configuration.

ZIA Cloud Applications
^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cloudApplications/policy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the DLP rules, Cloud App Control rules, Advanced Settings, Bandwidth Classes, and File Type Control rules.
  - Added `GET /cloudApplications/sslPolicy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the SSL Inspection rules.

ZIA Shadow IT Report
^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
- Added `PUT /cloudApplications/bulkUpdate` To Update application status and tag information for predefined or custom cloud applications based on the IDs specified
- Added `GET /cloudApplications/lite` Gets the list of predefined and custom cloud applications
- Added `GET /customTags` Gets the list of custom tags available to assign to cloud applications
- Added `POST /shadowIT/applications/export` Export the Shadow IT Report (in CSV format) for the cloud applications recognized by Zscaler based on their usage in your organization.
- Added `POST /shadowIT/applications/{entity}/exportCsv` Export the Shadow IT Report (in CSV format) for the list of users or known locations identified with using the cloud applications specified in the request.

ZIA Remote Assistance Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /remoteAssistance` to retrieve information about the Remote Assistance option.
  - Added `PUT /remoteAssistance` to update information about the Remote Assistance option. Using this option, you can allow Zscaler Support to access your organization's ZIA Admin Portal for a specified time period to troubleshoot issues.

ZIA Organization Details
^^^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /orgInformation` to retrieve detailed organization information, including headquarter location, geolocation, address, and contact details.
  - Added `GET /orgInformation/lite` to retrieve minimal organization information.
  - Added `GET /subscriptions` to retrieve information about the list of subscriptions enabled for your tenant. Subscriptions define the various features and levels of functionality that are available to your organization.

ZIA End User Notification
^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /eun` to retrieve information browser-based end user notification (EUN) configuration details.
  - Added `PUT /eun` to update the browser-based end user notification (EUN) configuration details.

ZIA Admin Audit Logs
^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /auditlogEntryReport` to retrieve the status of a request for an audit log report.
  - Added `POST /auditlogEntryReport` to create an audit log report for the specified time period and saves it as a CSV file.
  - Added `DELETE /auditlogEntryReport` to cancel the request to create an audit log report.
  - Added `GET /auditlogEntryReport/download` to download the most recently created audit log report.

ZIA Extranets
^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /extranet` to retrieve the list of extranets configured for the organization
  - Added `GET /extranet/lite` Retrieves the name-ID pairs of all extranets configured for an organization
  - Added `GET /extranet/{Id}` Retrieves information about an extranet based on the specified ID.
  - Added `POST /extranet` Adds a new extranet for the organization.
  - Added `PUT /extranet/{Id}` Updates an extranet based on the specified ID
  - Added `DELETE /extranet/{Id}` Deletes an extranet based on the specified ID

ZIA IOT Endpoint
^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA IOT API Endpoints:
  - Added `GET /iotDiscovery/deviceTypes` Retrieve the mapping between device type universally unique identifier (UUID) values and the device type names for all the device types supported by the Zscaler AI/ML.
  - Added `GET /iotDiscovery/categories` Retrieve the mapping between the device category universally unique identifier (UUID) values and the category names for all the device categories supported by the Zscaler AI/ML. The parent of device category is device type.
  - Added `GET /iotDiscovery/classifications` Retrieve the mapping between the device classification universally unique identifier (UUID) values and the classification names for all the device classifications supported by Zscaler AI/ML. The parent of device classification is device category.
  - Added `GET /iotDiscovery/deviceList` Retrieve a list of discovered devices with the following key contexts, IP address, location, ML auto-label, classification, category, and type.

ZIA 3rd-Party App Governance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /apps/app` to search the 3rd-Party App Governance App Catalog by either app ID or URL.
  - Added `POST /apps/app` to submis an app for analysis in the 3rd-Party App Governance Sandbox.
  - Added `GET /apps/search` to search for an app by name. Any app whose name contains the search term (appName) is returned.
  - Added `GET /app_views/list` to retrieve the list of custom views that you have configured in the 3rd-Party App Governance.
  - Added `GET /app_views/{appViewId}/apps` to retrieves all assets (i.e., apps) that are related to a specified argument (i.e., custom view).

ZIA Admin Role Endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /adminRoles/{roleId}` Retrieves the admin role based on the specified ID
    - Added `GET /adminRoles/lite` Retrieves a name and ID dictionary of all admin roles. The list only includes the name and ID for all admin roles.
    - Added `POST /adminRoles` Adds an admin role.
    - Added `PUT /adminRoles/{roleId}` Updates the admin role based on the specified ID.
    - Added `DELETE /adminRoles/{roleId}` Deletes the admin role based on the specified ID.

ZPA Credential Pool (New)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added new ZPA endpoint:
  - Added `GET /credential-pool` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}/credential` Given Privileged credential pool id gets mapped privileged credential info
  - Added `POST /credential-pool` Adds a new privileged credential pool for the specified customer.
  - Added `PUT /credential-pool/{id}` Updates the existing credential pool for the specified customer.
  - Added `DELETE /credential-pool/{id}` Updates the existing credential pool for the specified customer.

ZWA - Zscaler Workflow Automation (NEW)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added new ZWA endpoint:
  - Added `GET /dlp/v1/incidents/transactions/{transactionId}` Gets the list of all DLP incidents associated with the transaction ID
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}` Gets the DLP incident details based on the incident ID.
  - Added `DELETE /dlp/v1/incidents/{dlpIncidentId}` Deletes the DLP incident for the specified incident ID.
  - Added `GET /dlp/v1/incidents{dlpIncidentId}/change-history` Gets the details of updates made to an incident based on the given ID and timeline.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/tickets` Gets the information of the ticket generated for the incident. For example, ticket type, ticket ID, ticket status, etc.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/incident-groups/search` Filters a list of DLP incident groups to which the specified incident ID belongs.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/close` Updates the status of the incident to resolved and closes the incident with a resolution label and a resolution code.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/notes` Adds notes to the incident during updates or status changes.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/labels` Assign lables (a label name and it's associated value) to DLP incidents.
  - Added `POST /dlp/v1/incidents/search` Filters DLP incidents based on the given time range and the field values.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/triggers` Downloads the actual data that triggered the incident.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/evidence` Gets the evidence URL of the incident.

Cloud & Branch Connector - OneAPI Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Cloud & Branch Connector package is now compatible with OneAPI and Legacy API framework. Please refer to README for details.
(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Cloud & Branch Connector package has been renamed from `zcon` to `ztw`

ZTW Policy Management
^^^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ecRules/ecRdr` Retrieves the list of traffic forwarding rules.
    - Added `PUT /ecRules/ecRdr/{ruleId}` Updates a traffic forwarding rule configuration based on the specified ID.
    - Added `POST /ecRules/ecRdr` Creates a new traffic forwarding rule.
    - Added `GET /ecRules/ecRdr/count` Retrieves the count of traffic forwarding rules available in the Cloud & Branch Connector Admin Portal.

ZTW Policy Resources
^^^^^^^^^^^^^^^^^^^^^

(`#261 <https://github.com/zscaler/zscaler-sdk-python/pull/261>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ipSourceGroups` Retrieves the list of source IP groups.
    - Added `GET /ipSourceGroups/lite` Retrieves the list of source IP groups. This request retrieves basic information about the source IP groups, such as name and ID. For extensive details, use the GET /ipSourceGroups request.
    - Added `POST /ipSourceGroups` Adds a new custom source IP group.
    - Added `DELETE /ipSourceGroups/{ipGroupId}` Deletes a source IP group based on the specified ID.
    - Added `GET /ipDestinationGroups` Retrieves the list of destination IP groups.
    - Added `GET /ipDestinationGroups/lite` Retrieves the list of destination IP groups. This request retrieves basic information about the destination IP groups, ID, name, and type. For extensive details, use the GET /ipDestinationGroups request.
    - Added `POST /ipDestinationGroups` Adds a new custom destination IP group.
    - Added `DELETE /ipDestinationGroups/{ipGroupId}` Deletes the destination IP group based on the specified ID. Default destination groups that are automatically created cannot be deleted.
    - Added `GET /ipGroups` Retrieves the list of IP pools.
    - Added `GET /ipGroups/lite` Retrieves the list of IP pools. This request retrieves basic information about the IP pools, such as name and ID. For extensive details, use the GET /ipGroups request.
    - Added `POST /ipGroups` Adds a new custom IP pool.
    - Added `DELETE /ipGroups/{ipGroupId}` Deletes an IP pool based on the specified ID.
    - Added `GET /networkServices` Retrieves the list of all network services. The search parameters find matching values within the name or description attributes.
    - Added `POST /networkServices` Creates a new network service.
    - Added `PUT /networkServices/{serviceId}` Updates the network service information for the specified service ID.
    - Added `DELETE /networkServices/{serviceId}` Deletes the network service for the specified ID.
    - Added `GET /networkServicesGroups` Retrieves the list of network service groups.
    - Added `GET /zpaResources/applicationSegments` Retrieves the list of ZPA application segments that can be configured in traffic forwarding rule criteria.

1.0.2 (April, 22 2025) - BREAKING CHANGES
-----------------------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**


Zscaler OneAPI Support
-----------------------

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_): Added support for (`OneAPI <https://help.zscaler.com/zidentity/what-zidentity>`_) Oauth2 authentication support through (`Zidentity <https://help.zscaler.com/zidentity/what-zidentity>`_)

**NOTES**
  - Starting at v1.0.0 version this SDK provides dual API client functionality and is backwards compatible with the legacy Zscaler API framework.
  - The new OneAPI framework is compatible only with the following products `ZCC/ZIA/ZPA`.
  - The following products `ZTW` - Cloud Connector and `ZDX` and Zscaler Digital Experience, authentication methods remain unnaffected.
  - The package `ZCON` (Zscaler Cloud and Branch Connector) has been renamed to `ZTW`
  - The following products `ZWA` - Zscaler Workflow Automation authentication methods remain unnaffected.

Refer to the (`README <hhttps://github.com/zscaler/zscaler-sdk-python/blob/master/README.md>`_) page for details on client instantiation, and authentication requirements on each individual product.

**WARNING**: Attention Government customers. OneAPI and Zidentity is not currently supported for the following ZIA clouds: `zscalergov` and `zscalerten` or ZPA `GOV`, and `GOVUS`. 
See the Zscaler Legacy API Framework section in the (`README Docs <https://zscaler-sdk-python.readthedocs.io/en/latest/index.html>`_) for more information on how authenticate to these environments using the built-in Legacy API method.

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_): All API clients now support Config Setter object `ZCC/ZTW/ZDX/ZIA/ZPA/ZWA`

ZCC New Endpoints
^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZCC API Endpoints:
  - Added `GET /downloadServiceStatus` to download service status for all devices.
  - Added `GET /getDeviceCleanupInfo` to retrieve device cleanup information.
  - Added `PUT /setDeviceCleanupInfo` to cleanup device information.
  - Added `GET /getDeviceDetails` to retrieve device detailed information.
  - Added `GET /getAdminUsers` to retrieve mobile portal admin user.
  - Added `PUT /editAdminUser` to update mobile portal admin user.
  - Added `GET /getAdminUsersSyncInfo` to retrieve mobile portal admin user sync information.
  - Added `POST /syncZiaZdxAdminUsers` to retrieve mobile portal admin users ZIA and ZDX sync information.
  - Added `POST /syncZpaAdminUsers` to retrieve mobile portal admin users ZPA sync information.
  - Added `GET /getAdminRoles` to retrieve mobile portal admin roles.
  - Added `GET /getCompanyInfo` to retrieve company information.
  - Added `GET /getZdxGroupEntitlements` to retrieve ZDX Group entitlement enablement.
  - Added `PUT /updateZdxGroupEntitlement` to retrieve ZDX Group entitlement enablement.
  - Added `GET /updateZpaGroupEntitlement` to retrieve ZPA Group entitlement enablement.
  - Added `GET /web/policy/listByCompany` to retrieve Web Policy By Company ID.
  - Added `PUT /web/policy/activate` to activate mobile portal web policy
  - Added `PUT /web/policy/edit` to update mobile portal web policy
  - Added `DELETE /web/policy/{policyId}/delete` to delete mobile portal web policy.
  - Added `GET /webAppService/listByCompany` to retrieve Web App Service information By Company ID.
  - Added `GET /webFailOpenPolicy/listByCompany` to retrieve web Fail Open Policy information By Company ID.
  - Added `PUT /webFailOpenPolicy/edit` to update mobile portal web Fail Open Policy.
  - Added `GET /webForwardingProfile/listByCompany` to retrieve Web Forwarding Profile information By Company ID.
  - Added `POST /webForwardingProfile/edit` to create a Web Forwarding Profile.
  - Added `DELETE /webForwardingProfile/{profileId}/delete` to delete Web Forwarding Profile.
  - Added `GET /webTrustedNetwork/listByCompany` to retrieve multiple Web Trusted Network information By Company ID.
  - Added `POST /webTrustedNetwork/edit` to create Web Trusted Network resource.
  - Added `PUT /webTrustedNetwork/edit` to update Web Trusted Network resource.
  - Added `DELETE /webTrustedNetwork/{networkId}/delete` to delete Web Trusted Network resource.
  - Added `GET /getWebPrivacyInfo` to retrieve Web Privacy Info.
  - Added `GET /setWebPrivacyInfo` to update Web Privacy Info.

ZIA Sandbox Submission - BREAKING CHANGES
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Authentication to Zscaler Sandbox now use the following attributes during client instantiation.
 - `sandboxToken` - Can also be sourced from the `ZSCALER_SANDBOX_TOKEN` environment variable.
 - `sandboxCloud` - Can also be sourced from the `ZSCALER_SANDBOX_CLOUD` environment variable.

**NOTE** The previous `ZIA_SANDBOX_TOKEN` has been deprecated.

ZIA Sandbox Rules
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /sandboxRules` to retrieve the list of all Sandbox policy rules.
  - Added `GET /sandboxRules/{ruleId}` to retrieve the Sandbox policy rule information based on the specified ID.
  - Added `POST /sandboxRules` to add a Sandbox policy rule.
  - Added `PUT /sandboxRules/{ruleId}` to update the Sandbox policy rule configuration for the specified ID.
  - Added `DELETE /sandboxRules/{ruleId}` to delete the Sandbox policy rule based on the specified ID.

ZIA DNS Control Rules
^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallDnsRules` to retrieve the list of all DNS Control policy rules.
  - Added `GET /firewallDnsRules/{ruleId}` to retrieve the DNS Control policy rule information based on the specified ID.
  - Added `POST /firewallDnsRules` to add a DNS Control policy rules.
  - Added `PUT /firewallDnsRules/{ruleId}` to update the DNS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallDnsRules/{ruleId}` to delete the DNS Control policy rule based on the specified ID.

ZIA IPS Control Rules
^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallIpsRules` to retrieve the list of all IPS Control policy rules.
  - Added `GET /firewallIpsRules/{ruleId}` to retrieve the IPS Control policy rule information based on the specified ID.
  - Added `POST /firewallIpsRules` to add a IPS Control policy rule.
  - Added `PUT /firewallIpsRules/{ruleId}` to update the IPS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallIpsRules/{ruleId}` to delete the IPS Control policy rule based on the specified ID.

ZIA File Type Control Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /fileTypeRules` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/lite` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/{ruleId}` to retrieve the File Type Control policy rule information based on the specified ID.
  - Added `POST /fileTypeRules` to add a File Type Control policy rule.
  - Added `PUT /fileTypeRules/{ruleId}` to update the File Type Control policy rule configuration for the specified ID.
  - Added `DELETE /fileTypeRules/{ruleId}` to delete the File Type Control policy rule based on the specified ID.

ZIA Forwarding Control Policy - Proxy Gateways
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /proxyGateways` to retrieve the proxy gateway information.
  - Added `GET /proxyGateways/lite` to retrieve the name and ID of the proxy.

ZIA Cloud Nanolog Streaming Service (NSS)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /nssFeeds` to retrieve the cloud NSS feeds.
  - Added `GET /nssFeeds/{feedId}` to retrieve information about cloud NSS feed based on the specified ID.
  - Added `POST /nssFeeds` to add a new cloud NSS feed.
  - Added `PUT /nssFeeds/{feedId}` to update cloud NSS feed configuration based on the specified ID.
  - Added `DELETE /nssFeeds/{feedId}` to delete cloud NSS feed configuration based on the specified ID.
  - Added `GET /nssFeeds/feedOutputDefaults` to retrieve the default cloud NSS feed output format for different log types.
  - Added `GET /nssFeeds/testConnectivity/{feedId}` to test the connectivity of cloud NSS feed based on the specified ID
  - Added `POST /nssFeeds/validateFeedFormat` to validates the cloud NSS feed format and returns the validation result

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/advancedThreatSettings` to retrieve the advanced threat configuration settings.
  - Added `PUT /cyberThreatProtection/advancedThreatSettings` to update the advanced threat configuration settings.
  - Added `GET /cyberThreatProtection/maliciousUrls` to retrieve the malicious URLs added to the denylist in the Advanced Threat Protection (ATP) policy
  - Added `PUT /cyberThreatProtection/maliciousUrls` to updates the malicious URLs added to the denylist in ATP policy
  - Added `GET /cyberThreatProtection/securityExceptions` to retrieves information about the security exceptions configured for the ATP policy
  - Added `PUT /cyberThreatProtection/securityExceptions` to update security exceptions for the ATP policy

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/atpMalwareInspection` to retrieve the traffic inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareInspection` to update the traffic inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/atpMalwareProtocols` to retrieve the protocol inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareProtocols` to update the protocol inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/malwareSettings` to retrieve the malware protection policy configuration details
  - Added `PUT /cyberThreatProtection/malwareSettings` to update the malware protection policy configuration details.
  - Added `GET /cyberThreatProtection/malwarePolicy` to retrieve information about the security exceptions configured for the Malware Protection policy
  - Added `PUT /cyberThreatProtection/malwarePolicy` to update security exceptions for the Malware Protection policy.

ZIA URL & Cloud App Control Policy Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedUrlFilterAndCloudAppSettings` to retrieve information about URL and Cloud App Control advanced policy settings
  - Added `PUT /advancedUrlFilterAndCloudAppSettings` to update the URL and Cloud App Control advanced policy settings

ZIA Authentication Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /authSettings` to retrieve the organization's default authentication settings information, including authentication profile and Kerberos authentication information.
  - Added `GET /authSettings/lite` to retrieve organization's default authentication settings information.
  - Added `PUT /authSettings` to update the organization's default authentication settings information.

ZIA Advanced Settings
^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedSettings` to retrieve information about the advanced settings.
  - Added `PUT /advancedSettings` to update the advanced settings configuration.

ZIA Cloud Applications
^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cloudApplications/policy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the DLP rules, Cloud App Control rules, Advanced Settings, Bandwidth Classes, and File Type Control rules.
  - Added `GET /cloudApplications/sslPolicy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the SSL Inspection rules.

ZIA Shadow IT Report
^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
- Added `PUT /cloudApplications/bulkUpdate` To Update application status and tag information for predefined or custom cloud applications based on the IDs specified
- Added `GET /cloudApplications/lite` Gets the list of predefined and custom cloud applications
- Added `GET /customTags` Gets the list of custom tags available to assign to cloud applications
- Added `POST /shadowIT/applications/export` Export the Shadow IT Report (in CSV format) for the cloud applications recognized by Zscaler based on their usage in your organization.
- Added `POST /shadowIT/applications/{entity}/exportCsv` Export the Shadow IT Report (in CSV format) for the list of users or known locations identified with using the cloud applications specified in the request.

ZIA Remote Assistance Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /remoteAssistance` to retrieve information about the Remote Assistance option.
  - Added `PUT /remoteAssistance` to update information about the Remote Assistance option. Using this option, you can allow Zscaler Support to access your organization's ZIA Admin Portal for a specified time period to troubleshoot issues.

ZIA Organization Details
^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /orgInformation` to retrieve detailed organization information, including headquarter location, geolocation, address, and contact details.
  - Added `GET /orgInformation/lite` to retrieve minimal organization information.
  - Added `GET /subscriptions` to retrieve information about the list of subscriptions enabled for your tenant. Subscriptions define the various features and levels of functionality that are available to your organization.

ZIA End User Notification
^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /eun` to retrieve information browser-based end user notification (EUN) configuration details.
  - Added `PUT /eun` to update the browser-based end user notification (EUN) configuration details.

ZIA Admin Audit Logs
^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /auditlogEntryReport` to retrieve the status of a request for an audit log report.
  - Added `POST /auditlogEntryReport` to create an audit log report for the specified time period and saves it as a CSV file.
  - Added `DELETE /auditlogEntryReport` to cancel the request to create an audit log report.
  - Added `GET /auditlogEntryReport/download` to download the most recently created audit log report.

ZIA Extranets
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /extranet` to retrieve the list of extranets configured for the organization
  - Added `GET /extranet/lite` Retrieves the name-ID pairs of all extranets configured for an organization
  - Added `GET /extranet/{Id}` Retrieves information about an extranet based on the specified ID.
  - Added `POST /extranet` Adds a new extranet for the organization.
  - Added `PUT /extranet/{Id}` Updates an extranet based on the specified ID
  - Added `DELETE /extranet/{Id}` Deletes an extranet based on the specified ID

ZIA IOT Endpoint
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA IOT API Endpoints:
  - Added `GET /iotDiscovery/deviceTypes` Retrieve the mapping between device type universally unique identifier (UUID) values and the device type names for all the device types supported by the Zscaler AI/ML.
  - Added `GET /iotDiscovery/categories` Retrieve the mapping between the device category universally unique identifier (UUID) values and the category names for all the device categories supported by the Zscaler AI/ML. The parent of device category is device type.
  - Added `GET /iotDiscovery/classifications` Retrieve the mapping between the device classification universally unique identifier (UUID) values and the classification names for all the device classifications supported by Zscaler AI/ML. The parent of device classification is device category.
  - Added `GET /iotDiscovery/deviceList` Retrieve a list of discovered devices with the following key contexts, IP address, location, ML auto-label, classification, category, and type.

ZIA 3rd-Party App Governance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /apps/app` to search the 3rd-Party App Governance App Catalog by either app ID or URL.
  - Added `POST /apps/app` to submis an app for analysis in the 3rd-Party App Governance Sandbox.
  - Added `GET /apps/search` to search for an app by name. Any app whose name contains the search term (appName) is returned.
  - Added `GET /app_views/list` to retrieve the list of custom views that you have configured in the 3rd-Party App Governance.
  - Added `GET /app_views/{appViewId}/apps` to retrieves all assets (i.e., apps) that are related to a specified argument (i.e., custom view).

ZIA Admin Role Endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /adminRoles/{roleId}` Retrieves the admin role based on the specified ID
    - Added `GET /adminRoles/lite` Retrieves a name and ID dictionary of all admin roles. The list only includes the name and ID for all admin roles.
    - Added `POST /adminRoles` Adds an admin role.
    - Added `PUT /adminRoles/{roleId}` Updates the admin role based on the specified ID.
    - Added `DELETE /adminRoles/{roleId}` Deletes the admin role based on the specified ID.

ZPA Credential Pool (New)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added new ZPA endpoint:
  - Added `GET /credential-pool` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}/credential` Given Privileged credential pool id gets mapped privileged credential info
  - Added `POST /credential-pool` Adds a new privileged credential pool for the specified customer.
  - Added `PUT /credential-pool/{id}` Updates the existing credential pool for the specified customer.
  - Added `DELETE /credential-pool/{id}` Updates the existing credential pool for the specified customer.

ZWA - Zscaler Workflow Automation (NEW)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added new ZWA endpoint:
  - Added `GET /dlp/v1/incidents/transactions/{transactionId}` Gets the list of all DLP incidents associated with the transaction ID
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}` Gets the DLP incident details based on the incident ID.
  - Added `DELETE /dlp/v1/incidents/{dlpIncidentId}` Deletes the DLP incident for the specified incident ID.
  - Added `GET /dlp/v1/incidents{dlpIncidentId}/change-history` Gets the details of updates made to an incident based on the given ID and timeline.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/tickets` Gets the information of the ticket generated for the incident. For example, ticket type, ticket ID, ticket status, etc.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/incident-groups/search` Filters a list of DLP incident groups to which the specified incident ID belongs.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/close` Updates the status of the incident to resolved and closes the incident with a resolution label and a resolution code.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/notes` Adds notes to the incident during updates or status changes.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/labels` Assign lables (a label name and it's associated value) to DLP incidents.
  - Added `POST /dlp/v1/incidents/search` Filters DLP incidents based on the given time range and the field values.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/triggers` Downloads the actual data that triggered the incident.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/evidence` Gets the evidence URL of the incident.

Cloud & Branch Connector - OneAPI Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Cloud & Branch Connector package is now compatible with OneAPI and Legacy API framework. Please refer to README for details.
(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Cloud & Branch Connector package has been renamed from `zcon` to `ztw`

ZTW Policy Management
^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ecRules/ecRdr` Retrieves the list of traffic forwarding rules.
    - Added `PUT /ecRules/ecRdr/{ruleId}` Updates a traffic forwarding rule configuration based on the specified ID.
    - Added `POST /ecRules/ecRdr` Creates a new traffic forwarding rule.
    - Added `GET /ecRules/ecRdr/count` Retrieves the count of traffic forwarding rules available in the Cloud & Branch Connector Admin Portal.

ZTW Policy Resources
^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ipSourceGroups` Retrieves the list of source IP groups.
    - Added `GET /ipSourceGroups/lite` Retrieves the list of source IP groups. This request retrieves basic information about the source IP groups, such as name and ID. For extensive details, use the GET /ipSourceGroups request.
    - Added `POST /ipSourceGroups` Adds a new custom source IP group.
    - Added `DELETE /ipSourceGroups/{ipGroupId}` Deletes a source IP group based on the specified ID.
    - Added `GET /ipDestinationGroups` Retrieves the list of destination IP groups.
    - Added `GET /ipDestinationGroups/lite` Retrieves the list of destination IP groups. This request retrieves basic information about the destination IP groups, ID, name, and type. For extensive details, use the GET /ipDestinationGroups request.
    - Added `POST /ipDestinationGroups` Adds a new custom destination IP group.
    - Added `DELETE /ipDestinationGroups/{ipGroupId}` Deletes the destination IP group based on the specified ID. Default destination groups that are automatically created cannot be deleted.
    - Added `GET /ipGroups` Retrieves the list of IP pools.
    - Added `GET /ipGroups/lite` Retrieves the list of IP pools. This request retrieves basic information about the IP pools, such as name and ID. For extensive details, use the GET /ipGroups request.
    - Added `POST /ipGroups` Adds a new custom IP pool.
    - Added `DELETE /ipGroups/{ipGroupId}` Deletes an IP pool based on the specified ID.
    - Added `GET /networkServices` Retrieves the list of all network services. The search parameters find matching values within the name or description attributes.
    - Added `POST /networkServices` Creates a new network service.
    - Added `PUT /networkServices/{serviceId}` Updates the network service information for the specified service ID.
    - Added `DELETE /networkServices/{serviceId}` Deletes the network service for the specified ID.
    - Added `GET /networkServicesGroups` Retrieves the list of network service groups.
    - Added `GET /zpaResources/applicationSegments` Retrieves the list of ZPA application segments that can be configured in traffic forwarding rule criteria.

1.0.1 (April, 22 2025) - BREAKING CHANGES
-----------------------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**


Zscaler OneAPI Support
-----------------------

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_): Added support for (`OneAPI <https://help.zscaler.com/zidentity/what-zidentity>`_) Oauth2 authentication support through (`Zidentity <https://help.zscaler.com/zidentity/what-zidentity>`_)

**NOTES**
  - Starting at v1.0.0 version this SDK provides dual API client functionality and is backwards compatible with the legacy Zscaler API framework.
  - The new OneAPI framework is compatible only with the following products `ZCC/ZIA/ZPA`.
  - The following products `ZTW` - Cloud Connector and `ZDX` and Zscaler Digital Experience, authentication methods remain unnaffected.
  - The package `ZCON` (Zscaler Cloud and Branch Connector) has been renamed to `ZTW`
  - The following products `ZWA` - Zscaler Workflow Automation authentication methods remain unnaffected.

Refer to the (`README <hhttps://github.com/zscaler/zscaler-sdk-python/blob/master/README.md>`_) page for details on client instantiation, and authentication requirements on each individual product.

**WARNING**: Attention Government customers. OneAPI and Zidentity is not currently supported for the following ZIA clouds: `zscalergov` and `zscalerten` or ZPA `GOV`, and `GOVUS`. 
See the Zscaler Legacy API Framework section in the (`README Docs <https://zscaler-sdk-python.readthedocs.io/en/latest/index.html>`_) for more information on how authenticate to these environments using the built-in Legacy API method.

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_): All API clients now support Config Setter object `ZCC/ZTW/ZDX/ZIA/ZPA/ZWA`

ZCC New Endpoints
^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZCC API Endpoints:
  - Added `GET /downloadServiceStatus` to download service status for all devices.
  - Added `GET /getDeviceCleanupInfo` to retrieve device cleanup information.
  - Added `PUT /setDeviceCleanupInfo` to cleanup device information.
  - Added `GET /getDeviceDetails` to retrieve device detailed information.
  - Added `GET /getAdminUsers` to retrieve mobile portal admin user.
  - Added `PUT /editAdminUser` to update mobile portal admin user.
  - Added `GET /getAdminUsersSyncInfo` to retrieve mobile portal admin user sync information.
  - Added `POST /syncZiaZdxAdminUsers` to retrieve mobile portal admin users ZIA and ZDX sync information.
  - Added `POST /syncZpaAdminUsers` to retrieve mobile portal admin users ZPA sync information.
  - Added `GET /getAdminRoles` to retrieve mobile portal admin roles.
  - Added `GET /getCompanyInfo` to retrieve company information.
  - Added `GET /getZdxGroupEntitlements` to retrieve ZDX Group entitlement enablement.
  - Added `PUT /updateZdxGroupEntitlement` to retrieve ZDX Group entitlement enablement.
  - Added `GET /updateZpaGroupEntitlement` to retrieve ZPA Group entitlement enablement.
  - Added `GET /web/policy/listByCompany` to retrieve Web Policy By Company ID.
  - Added `PUT /web/policy/activate` to activate mobile portal web policy
  - Added `PUT /web/policy/edit` to update mobile portal web policy
  - Added `DELETE /web/policy/{policyId}/delete` to delete mobile portal web policy.
  - Added `GET /webAppService/listByCompany` to retrieve Web App Service information By Company ID.
  - Added `GET /webFailOpenPolicy/listByCompany` to retrieve web Fail Open Policy information By Company ID.
  - Added `PUT /webFailOpenPolicy/edit` to update mobile portal web Fail Open Policy.
  - Added `GET /webForwardingProfile/listByCompany` to retrieve Web Forwarding Profile information By Company ID.
  - Added `POST /webForwardingProfile/edit` to create a Web Forwarding Profile.
  - Added `DELETE /webForwardingProfile/{profileId}/delete` to delete Web Forwarding Profile.
  - Added `GET /webTrustedNetwork/listByCompany` to retrieve multiple Web Trusted Network information By Company ID.
  - Added `POST /webTrustedNetwork/edit` to create Web Trusted Network resource.
  - Added `PUT /webTrustedNetwork/edit` to update Web Trusted Network resource.
  - Added `DELETE /webTrustedNetwork/{networkId}/delete` to delete Web Trusted Network resource.
  - Added `GET /getWebPrivacyInfo` to retrieve Web Privacy Info.
  - Added `GET /setWebPrivacyInfo` to update Web Privacy Info.

ZIA Sandbox Submission - BREAKING CHANGES
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Authentication to Zscaler Sandbox now use the following attributes during client instantiation.
 - `sandboxToken` - Can also be sourced from the `ZSCALER_SANDBOX_TOKEN` environment variable.
 - `sandboxCloud` - Can also be sourced from the `ZSCALER_SANDBOX_CLOUD` environment variable.

**NOTE** The previous `ZIA_SANDBOX_TOKEN` has been deprecated.

ZIA Sandbox Rules
^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /sandboxRules` to retrieve the list of all Sandbox policy rules.
  - Added `GET /sandboxRules/{ruleId}` to retrieve the Sandbox policy rule information based on the specified ID.
  - Added `POST /sandboxRules` to add a Sandbox policy rule.
  - Added `PUT /sandboxRules/{ruleId}` to update the Sandbox policy rule configuration for the specified ID.
  - Added `DELETE /sandboxRules/{ruleId}` to delete the Sandbox policy rule based on the specified ID.

ZIA DNS Control Rules
^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallDnsRules` to retrieve the list of all DNS Control policy rules.
  - Added `GET /firewallDnsRules/{ruleId}` to retrieve the DNS Control policy rule information based on the specified ID.
  - Added `POST /firewallDnsRules` to add a DNS Control policy rules.
  - Added `PUT /firewallDnsRules/{ruleId}` to update the DNS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallDnsRules/{ruleId}` to delete the DNS Control policy rule based on the specified ID.

ZIA IPS Control Rules
^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallIpsRules` to retrieve the list of all IPS Control policy rules.
  - Added `GET /firewallIpsRules/{ruleId}` to retrieve the IPS Control policy rule information based on the specified ID.
  - Added `POST /firewallIpsRules` to add a IPS Control policy rule.
  - Added `PUT /firewallIpsRules/{ruleId}` to update the IPS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallIpsRules/{ruleId}` to delete the IPS Control policy rule based on the specified ID.

ZIA File Type Control Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /fileTypeRules` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/lite` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/{ruleId}` to retrieve the File Type Control policy rule information based on the specified ID.
  - Added `POST /fileTypeRules` to add a File Type Control policy rule.
  - Added `PUT /fileTypeRules/{ruleId}` to update the File Type Control policy rule configuration for the specified ID.
  - Added `DELETE /fileTypeRules/{ruleId}` to delete the File Type Control policy rule based on the specified ID.

ZIA Forwarding Control Policy - Proxy Gateways
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /proxyGateways` to retrieve the proxy gateway information.
  - Added `GET /proxyGateways/lite` to retrieve the name and ID of the proxy.

ZIA Cloud Nanolog Streaming Service (NSS)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /nssFeeds` to retrieve the cloud NSS feeds.
  - Added `GET /nssFeeds/{feedId}` to retrieve information about cloud NSS feed based on the specified ID.
  - Added `POST /nssFeeds` to add a new cloud NSS feed.
  - Added `PUT /nssFeeds/{feedId}` to update cloud NSS feed configuration based on the specified ID.
  - Added `DELETE /nssFeeds/{feedId}` to delete cloud NSS feed configuration based on the specified ID.
  - Added `GET /nssFeeds/feedOutputDefaults` to retrieve the default cloud NSS feed output format for different log types.
  - Added `GET /nssFeeds/testConnectivity/{feedId}` to test the connectivity of cloud NSS feed based on the specified ID
  - Added `POST /nssFeeds/validateFeedFormat` to validates the cloud NSS feed format and returns the validation result

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/advancedThreatSettings` to retrieve the advanced threat configuration settings.
  - Added `PUT /cyberThreatProtection/advancedThreatSettings` to update the advanced threat configuration settings.
  - Added `GET /cyberThreatProtection/maliciousUrls` to retrieve the malicious URLs added to the denylist in the Advanced Threat Protection (ATP) policy
  - Added `PUT /cyberThreatProtection/maliciousUrls` to updates the malicious URLs added to the denylist in ATP policy
  - Added `GET /cyberThreatProtection/securityExceptions` to retrieves information about the security exceptions configured for the ATP policy
  - Added `PUT /cyberThreatProtection/securityExceptions` to update security exceptions for the ATP policy

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/atpMalwareInspection` to retrieve the traffic inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareInspection` to update the traffic inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/atpMalwareProtocols` to retrieve the protocol inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareProtocols` to update the protocol inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/malwareSettings` to retrieve the malware protection policy configuration details
  - Added `PUT /cyberThreatProtection/malwareSettings` to update the malware protection policy configuration details.
  - Added `GET /cyberThreatProtection/malwarePolicy` to retrieve information about the security exceptions configured for the Malware Protection policy
  - Added `PUT /cyberThreatProtection/malwarePolicy` to update security exceptions for the Malware Protection policy.

ZIA URL & Cloud App Control Policy Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedUrlFilterAndCloudAppSettings` to retrieve information about URL and Cloud App Control advanced policy settings
  - Added `PUT /advancedUrlFilterAndCloudAppSettings` to update the URL and Cloud App Control advanced policy settings

ZIA Authentication Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /authSettings` to retrieve the organization's default authentication settings information, including authentication profile and Kerberos authentication information.
  - Added `GET /authSettings/lite` to retrieve organization's default authentication settings information.
  - Added `PUT /authSettings` to update the organization's default authentication settings information.

ZIA Advanced Settings
^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedSettings` to retrieve information about the advanced settings.
  - Added `PUT /advancedSettings` to update the advanced settings configuration.

ZIA Cloud Applications
^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cloudApplications/policy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the DLP rules, Cloud App Control rules, Advanced Settings, Bandwidth Classes, and File Type Control rules.
  - Added `GET /cloudApplications/sslPolicy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the SSL Inspection rules.

ZIA Shadow IT Report
^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
- Added `PUT /cloudApplications/bulkUpdate` To Update application status and tag information for predefined or custom cloud applications based on the IDs specified
- Added `GET /cloudApplications/lite` Gets the list of predefined and custom cloud applications
- Added `GET /customTags` Gets the list of custom tags available to assign to cloud applications
- Added `POST /shadowIT/applications/export` Export the Shadow IT Report (in CSV format) for the cloud applications recognized by Zscaler based on their usage in your organization.
- Added `POST /shadowIT/applications/{entity}/exportCsv` Export the Shadow IT Report (in CSV format) for the list of users or known locations identified with using the cloud applications specified in the request.

ZIA Remote Assistance Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /remoteAssistance` to retrieve information about the Remote Assistance option.
  - Added `PUT /remoteAssistance` to update information about the Remote Assistance option. Using this option, you can allow Zscaler Support to access your organization's ZIA Admin Portal for a specified time period to troubleshoot issues.

ZIA Organization Details
^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /orgInformation` to retrieve detailed organization information, including headquarter location, geolocation, address, and contact details.
  - Added `GET /orgInformation/lite` to retrieve minimal organization information.
  - Added `GET /subscriptions` to retrieve information about the list of subscriptions enabled for your tenant. Subscriptions define the various features and levels of functionality that are available to your organization.

ZIA End User Notification
^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /eun` to retrieve information browser-based end user notification (EUN) configuration details.
  - Added `PUT /eun` to update the browser-based end user notification (EUN) configuration details.

ZIA Admin Audit Logs
^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /auditlogEntryReport` to retrieve the status of a request for an audit log report.
  - Added `POST /auditlogEntryReport` to create an audit log report for the specified time period and saves it as a CSV file.
  - Added `DELETE /auditlogEntryReport` to cancel the request to create an audit log report.
  - Added `GET /auditlogEntryReport/download` to download the most recently created audit log report.

ZIA Extranets
^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /extranet` to retrieve the list of extranets configured for the organization
  - Added `GET /extranet/lite` Retrieves the name-ID pairs of all extranets configured for an organization
  - Added `GET /extranet/{Id}` Retrieves information about an extranet based on the specified ID.
  - Added `POST /extranet` Adds a new extranet for the organization.
  - Added `PUT /extranet/{Id}` Updates an extranet based on the specified ID
  - Added `DELETE /extranet/{Id}` Deletes an extranet based on the specified ID

ZIA IOT Endpoint
^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA IOT API Endpoints:
  - Added `GET /iotDiscovery/deviceTypes` Retrieve the mapping between device type universally unique identifier (UUID) values and the device type names for all the device types supported by the Zscaler AI/ML.
  - Added `GET /iotDiscovery/categories` Retrieve the mapping between the device category universally unique identifier (UUID) values and the category names for all the device categories supported by the Zscaler AI/ML. The parent of device category is device type.
  - Added `GET /iotDiscovery/classifications` Retrieve the mapping between the device classification universally unique identifier (UUID) values and the classification names for all the device classifications supported by Zscaler AI/ML. The parent of device classification is device category.
  - Added `GET /iotDiscovery/deviceList` Retrieve a list of discovered devices with the following key contexts, IP address, location, ML auto-label, classification, category, and type.

ZIA 3rd-Party App Governance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /apps/app` to search the 3rd-Party App Governance App Catalog by either app ID or URL.
  - Added `POST /apps/app` to submis an app for analysis in the 3rd-Party App Governance Sandbox.
  - Added `GET /apps/search` to search for an app by name. Any app whose name contains the search term (appName) is returned.
  - Added `GET /app_views/list` to retrieve the list of custom views that you have configured in the 3rd-Party App Governance.
  - Added `GET /app_views/{appViewId}/apps` to retrieves all assets (i.e., apps) that are related to a specified argument (i.e., custom view).

ZIA Admin Role Endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /adminRoles/{roleId}` Retrieves the admin role based on the specified ID
    - Added `GET /adminRoles/lite` Retrieves a name and ID dictionary of all admin roles. The list only includes the name and ID for all admin roles.
    - Added `POST /adminRoles` Adds an admin role.
    - Added `PUT /adminRoles/{roleId}` Updates the admin role based on the specified ID.
    - Added `DELETE /adminRoles/{roleId}` Deletes the admin role based on the specified ID.

ZPA Credential Pool (New)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added new ZPA endpoint:
  - Added `GET /credential-pool` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}/credential` Given Privileged credential pool id gets mapped privileged credential info
  - Added `POST /credential-pool` Adds a new privileged credential pool for the specified customer.
  - Added `PUT /credential-pool/{id}` Updates the existing credential pool for the specified customer.
  - Added `DELETE /credential-pool/{id}` Updates the existing credential pool for the specified customer.

ZWA - Zscaler Workflow Automation (NEW)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added new ZWA endpoint:
  - Added `GET /dlp/v1/incidents/transactions/{transactionId}` Gets the list of all DLP incidents associated with the transaction ID
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}` Gets the DLP incident details based on the incident ID.
  - Added `DELETE /dlp/v1/incidents/{dlpIncidentId}` Deletes the DLP incident for the specified incident ID.
  - Added `GET /dlp/v1/incidents{dlpIncidentId}/change-history` Gets the details of updates made to an incident based on the given ID and timeline.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/tickets` Gets the information of the ticket generated for the incident. For example, ticket type, ticket ID, ticket status, etc.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/incident-groups/search` Filters a list of DLP incident groups to which the specified incident ID belongs.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/close` Updates the status of the incident to resolved and closes the incident with a resolution label and a resolution code.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/notes` Adds notes to the incident during updates or status changes.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/labels` Assign lables (a label name and it's associated value) to DLP incidents.
  - Added `POST /dlp/v1/incidents/search` Filters DLP incidents based on the given time range and the field values.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/triggers` Downloads the actual data that triggered the incident.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/evidence` Gets the evidence URL of the incident.

Cloud & Branch Connector - OneAPI Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Cloud & Branch Connector package is now compatible with OneAPI and Legacy API framework. Please refer to README for details.
(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Cloud & Branch Connector package has been renamed from `zcon` to `ztw`

ZTW Policy Management
^^^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ecRules/ecRdr` Retrieves the list of traffic forwarding rules.
    - Added `PUT /ecRules/ecRdr/{ruleId}` Updates a traffic forwarding rule configuration based on the specified ID.
    - Added `POST /ecRules/ecRdr` Creates a new traffic forwarding rule.
    - Added `GET /ecRules/ecRdr/count` Retrieves the count of traffic forwarding rules available in the Cloud & Branch Connector Admin Portal.

ZTW Policy Resources
^^^^^^^^^^^^^^^^^^^^^

(`#260 <https://github.com/zscaler/zscaler-sdk-python/pull/260>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ipSourceGroups` Retrieves the list of source IP groups.
    - Added `GET /ipSourceGroups/lite` Retrieves the list of source IP groups. This request retrieves basic information about the source IP groups, such as name and ID. For extensive details, use the GET /ipSourceGroups request.
    - Added `POST /ipSourceGroups` Adds a new custom source IP group.
    - Added `DELETE /ipSourceGroups/{ipGroupId}` Deletes a source IP group based on the specified ID.
    - Added `GET /ipDestinationGroups` Retrieves the list of destination IP groups.
    - Added `GET /ipDestinationGroups/lite` Retrieves the list of destination IP groups. This request retrieves basic information about the destination IP groups, ID, name, and type. For extensive details, use the GET /ipDestinationGroups request.
    - Added `POST /ipDestinationGroups` Adds a new custom destination IP group.
    - Added `DELETE /ipDestinationGroups/{ipGroupId}` Deletes the destination IP group based on the specified ID. Default destination groups that are automatically created cannot be deleted.
    - Added `GET /ipGroups` Retrieves the list of IP pools.
    - Added `GET /ipGroups/lite` Retrieves the list of IP pools. This request retrieves basic information about the IP pools, such as name and ID. For extensive details, use the GET /ipGroups request.
    - Added `POST /ipGroups` Adds a new custom IP pool.
    - Added `DELETE /ipGroups/{ipGroupId}` Deletes an IP pool based on the specified ID.
    - Added `GET /networkServices` Retrieves the list of all network services. The search parameters find matching values within the name or description attributes.
    - Added `POST /networkServices` Creates a new network service.
    - Added `PUT /networkServices/{serviceId}` Updates the network service information for the specified service ID.
    - Added `DELETE /networkServices/{serviceId}` Deletes the network service for the specified ID.
    - Added `GET /networkServicesGroups` Retrieves the list of network service groups.
    - Added `GET /zpaResources/applicationSegments` Retrieves the list of ZPA application segments that can be configured in traffic forwarding rule criteria.

1.0.1 (April, 22 2025) - BREAKING CHANGES
-----------------------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**


Zscaler OneAPI Support
-----------------------

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_): Added support for (`OneAPI <https://help.zscaler.com/zidentity/what-zidentity>`_) Oauth2 authentication support through (`Zidentity <https://help.zscaler.com/zidentity/what-zidentity>`_)

**NOTES**
  - Starting at v1.0.0 version this SDK provides dual API client functionality and is backwards compatible with the legacy Zscaler API framework.
  - The new OneAPI framework is compatible only with the following products `ZCC/ZIA/ZPA`.
  - The following products `ZTW` - Cloud Connector and `ZDX` and Zscaler Digital Experience, authentication methods remain unnaffected.
  - The package `ZCON` (Zscaler Cloud and Branch Connector) has been renamed to `ZTW`
  - The following products `ZWA` - Zscaler Workflow Automation authentication methods remain unnaffected.

Refer to the (`README <hhttps://github.com/zscaler/zscaler-sdk-python/blob/master/README.md>`_) page for details on client instantiation, and authentication requirements on each individual product.

**WARNING**: Attention Government customers. OneAPI and Zidentity is not currently supported for the following ZIA clouds: `zscalergov` and `zscalerten` or ZPA `GOV`, and `GOVUS`. 
See the Zscaler Legacy API Framework section in the (`README Docs <https://zscaler-sdk-python.readthedocs.io/en/latest/index.html>`_) for more information on how authenticate to these environments using the built-in Legacy API method.

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_): All API clients now support Config Setter object `ZCC/ZTW/ZDX/ZIA/ZPA/ZWA`

ZCC New Endpoints
^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZCC API Endpoints:
  - Added `GET /downloadServiceStatus` to download service status for all devices.
  - Added `GET /getDeviceCleanupInfo` to retrieve device cleanup information.
  - Added `PUT /setDeviceCleanupInfo` to cleanup device information.
  - Added `GET /getDeviceDetails` to retrieve device detailed information.
  - Added `GET /getAdminUsers` to retrieve mobile portal admin user.
  - Added `PUT /editAdminUser` to update mobile portal admin user.
  - Added `GET /getAdminUsersSyncInfo` to retrieve mobile portal admin user sync information.
  - Added `POST /syncZiaZdxAdminUsers` to retrieve mobile portal admin users ZIA and ZDX sync information.
  - Added `POST /syncZpaAdminUsers` to retrieve mobile portal admin users ZPA sync information.
  - Added `GET /getAdminRoles` to retrieve mobile portal admin roles.
  - Added `GET /getCompanyInfo` to retrieve company information.
  - Added `GET /getZdxGroupEntitlements` to retrieve ZDX Group entitlement enablement.
  - Added `PUT /updateZdxGroupEntitlement` to retrieve ZDX Group entitlement enablement.
  - Added `GET /updateZpaGroupEntitlement` to retrieve ZPA Group entitlement enablement.
  - Added `GET /web/policy/listByCompany` to retrieve Web Policy By Company ID.
  - Added `PUT /web/policy/activate` to activate mobile portal web policy
  - Added `PUT /web/policy/edit` to update mobile portal web policy
  - Added `DELETE /web/policy/{policyId}/delete` to delete mobile portal web policy.
  - Added `GET /webAppService/listByCompany` to retrieve Web App Service information By Company ID.
  - Added `GET /webFailOpenPolicy/listByCompany` to retrieve web Fail Open Policy information By Company ID.
  - Added `PUT /webFailOpenPolicy/edit` to update mobile portal web Fail Open Policy.
  - Added `GET /webForwardingProfile/listByCompany` to retrieve Web Forwarding Profile information By Company ID.
  - Added `POST /webForwardingProfile/edit` to create a Web Forwarding Profile.
  - Added `DELETE /webForwardingProfile/{profileId}/delete` to delete Web Forwarding Profile.
  - Added `GET /webTrustedNetwork/listByCompany` to retrieve multiple Web Trusted Network information By Company ID.
  - Added `POST /webTrustedNetwork/edit` to create Web Trusted Network resource.
  - Added `PUT /webTrustedNetwork/edit` to update Web Trusted Network resource.
  - Added `DELETE /webTrustedNetwork/{networkId}/delete` to delete Web Trusted Network resource.
  - Added `GET /getWebPrivacyInfo` to retrieve Web Privacy Info.
  - Added `GET /setWebPrivacyInfo` to update Web Privacy Info.

ZIA Sandbox Submission - BREAKING CHANGES
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Authentication to Zscaler Sandbox now use the following attributes during client instantiation.
 - `sandboxToken` - Can also be sourced from the `ZSCALER_SANDBOX_TOKEN` environment variable.
 - `sandboxCloud` - Can also be sourced from the `ZSCALER_SANDBOX_CLOUD` environment variable.

**NOTE** The previous `ZIA_SANDBOX_TOKEN` has been deprecated.

ZIA Sandbox Rules
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /sandboxRules` to retrieve the list of all Sandbox policy rules.
  - Added `GET /sandboxRules/{ruleId}` to retrieve the Sandbox policy rule information based on the specified ID.
  - Added `POST /sandboxRules` to add a Sandbox policy rule.
  - Added `PUT /sandboxRules/{ruleId}` to update the Sandbox policy rule configuration for the specified ID.
  - Added `DELETE /sandboxRules/{ruleId}` to delete the Sandbox policy rule based on the specified ID.

ZIA DNS Control Rules
^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallDnsRules` to retrieve the list of all DNS Control policy rules.
  - Added `GET /firewallDnsRules/{ruleId}` to retrieve the DNS Control policy rule information based on the specified ID.
  - Added `POST /firewallDnsRules` to add a DNS Control policy rules.
  - Added `PUT /firewallDnsRules/{ruleId}` to update the DNS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallDnsRules/{ruleId}` to delete the DNS Control policy rule based on the specified ID.

ZIA IPS Control Rules
^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallIpsRules` to retrieve the list of all IPS Control policy rules.
  - Added `GET /firewallIpsRules/{ruleId}` to retrieve the IPS Control policy rule information based on the specified ID.
  - Added `POST /firewallIpsRules` to add a IPS Control policy rule.
  - Added `PUT /firewallIpsRules/{ruleId}` to update the IPS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallIpsRules/{ruleId}` to delete the IPS Control policy rule based on the specified ID.

ZIA File Type Control Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /fileTypeRules` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/lite` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/{ruleId}` to retrieve the File Type Control policy rule information based on the specified ID.
  - Added `POST /fileTypeRules` to add a File Type Control policy rule.
  - Added `PUT /fileTypeRules/{ruleId}` to update the File Type Control policy rule configuration for the specified ID.
  - Added `DELETE /fileTypeRules/{ruleId}` to delete the File Type Control policy rule based on the specified ID.

ZIA Forwarding Control Policy - Proxy Gateways
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /proxyGateways` to retrieve the proxy gateway information.
  - Added `GET /proxyGateways/lite` to retrieve the name and ID of the proxy.

ZIA Cloud Nanolog Streaming Service (NSS)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /nssFeeds` to retrieve the cloud NSS feeds.
  - Added `GET /nssFeeds/{feedId}` to retrieve information about cloud NSS feed based on the specified ID.
  - Added `POST /nssFeeds` to add a new cloud NSS feed.
  - Added `PUT /nssFeeds/{feedId}` to update cloud NSS feed configuration based on the specified ID.
  - Added `DELETE /nssFeeds/{feedId}` to delete cloud NSS feed configuration based on the specified ID.
  - Added `GET /nssFeeds/feedOutputDefaults` to retrieve the default cloud NSS feed output format for different log types.
  - Added `GET /nssFeeds/testConnectivity/{feedId}` to test the connectivity of cloud NSS feed based on the specified ID
  - Added `POST /nssFeeds/validateFeedFormat` to validates the cloud NSS feed format and returns the validation result

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/advancedThreatSettings` to retrieve the advanced threat configuration settings.
  - Added `PUT /cyberThreatProtection/advancedThreatSettings` to update the advanced threat configuration settings.
  - Added `GET /cyberThreatProtection/maliciousUrls` to retrieve the malicious URLs added to the denylist in the Advanced Threat Protection (ATP) policy
  - Added `PUT /cyberThreatProtection/maliciousUrls` to updates the malicious URLs added to the denylist in ATP policy
  - Added `GET /cyberThreatProtection/securityExceptions` to retrieves information about the security exceptions configured for the ATP policy
  - Added `PUT /cyberThreatProtection/securityExceptions` to update security exceptions for the ATP policy

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/atpMalwareInspection` to retrieve the traffic inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareInspection` to update the traffic inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/atpMalwareProtocols` to retrieve the protocol inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareProtocols` to update the protocol inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/malwareSettings` to retrieve the malware protection policy configuration details
  - Added `PUT /cyberThreatProtection/malwareSettings` to update the malware protection policy configuration details.
  - Added `GET /cyberThreatProtection/malwarePolicy` to retrieve information about the security exceptions configured for the Malware Protection policy
  - Added `PUT /cyberThreatProtection/malwarePolicy` to update security exceptions for the Malware Protection policy.

ZIA URL & Cloud App Control Policy Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedUrlFilterAndCloudAppSettings` to retrieve information about URL and Cloud App Control advanced policy settings
  - Added `PUT /advancedUrlFilterAndCloudAppSettings` to update the URL and Cloud App Control advanced policy settings

ZIA Authentication Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /authSettings` to retrieve the organization's default authentication settings information, including authentication profile and Kerberos authentication information.
  - Added `GET /authSettings/lite` to retrieve organization's default authentication settings information.
  - Added `PUT /authSettings` to update the organization's default authentication settings information.

ZIA Advanced Settings
^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedSettings` to retrieve information about the advanced settings.
  - Added `PUT /advancedSettings` to update the advanced settings configuration.

ZIA Cloud Applications
^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cloudApplications/policy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the DLP rules, Cloud App Control rules, Advanced Settings, Bandwidth Classes, and File Type Control rules.
  - Added `GET /cloudApplications/sslPolicy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the SSL Inspection rules.

ZIA Shadow IT Report
^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
- Added `PUT /cloudApplications/bulkUpdate` To Update application status and tag information for predefined or custom cloud applications based on the IDs specified
- Added `GET /cloudApplications/lite` Gets the list of predefined and custom cloud applications
- Added `GET /customTags` Gets the list of custom tags available to assign to cloud applications
- Added `POST /shadowIT/applications/export` Export the Shadow IT Report (in CSV format) for the cloud applications recognized by Zscaler based on their usage in your organization.
- Added `POST /shadowIT/applications/{entity}/exportCsv` Export the Shadow IT Report (in CSV format) for the list of users or known locations identified with using the cloud applications specified in the request.

ZIA Remote Assistance Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /remoteAssistance` to retrieve information about the Remote Assistance option.
  - Added `PUT /remoteAssistance` to update information about the Remote Assistance option. Using this option, you can allow Zscaler Support to access your organization's ZIA Admin Portal for a specified time period to troubleshoot issues.

ZIA Organization Details
^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /orgInformation` to retrieve detailed organization information, including headquarter location, geolocation, address, and contact details.
  - Added `GET /orgInformation/lite` to retrieve minimal organization information.
  - Added `GET /subscriptions` to retrieve information about the list of subscriptions enabled for your tenant. Subscriptions define the various features and levels of functionality that are available to your organization.

ZIA End User Notification
^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /eun` to retrieve information browser-based end user notification (EUN) configuration details.
  - Added `PUT /eun` to update the browser-based end user notification (EUN) configuration details.

ZIA Admin Audit Logs
^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /auditlogEntryReport` to retrieve the status of a request for an audit log report.
  - Added `POST /auditlogEntryReport` to create an audit log report for the specified time period and saves it as a CSV file.
  - Added `DELETE /auditlogEntryReport` to cancel the request to create an audit log report.
  - Added `GET /auditlogEntryReport/download` to download the most recently created audit log report.

ZIA Extranets
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /extranet` to retrieve the list of extranets configured for the organization
  - Added `GET /extranet/lite` Retrieves the name-ID pairs of all extranets configured for an organization
  - Added `GET /extranet/{Id}` Retrieves information about an extranet based on the specified ID.
  - Added `POST /extranet` Adds a new extranet for the organization.
  - Added `PUT /extranet/{Id}` Updates an extranet based on the specified ID
  - Added `DELETE /extranet/{Id}` Deletes an extranet based on the specified ID

ZIA IOT Endpoint
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA IOT API Endpoints:
  - Added `GET /iotDiscovery/deviceTypes` Retrieve the mapping between device type universally unique identifier (UUID) values and the device type names for all the device types supported by the Zscaler AI/ML.
  - Added `GET /iotDiscovery/categories` Retrieve the mapping between the device category universally unique identifier (UUID) values and the category names for all the device categories supported by the Zscaler AI/ML. The parent of device category is device type.
  - Added `GET /iotDiscovery/classifications` Retrieve the mapping between the device classification universally unique identifier (UUID) values and the classification names for all the device classifications supported by Zscaler AI/ML. The parent of device classification is device category.
  - Added `GET /iotDiscovery/deviceList` Retrieve a list of discovered devices with the following key contexts, IP address, location, ML auto-label, classification, category, and type.

ZIA 3rd-Party App Governance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /apps/app` to search the 3rd-Party App Governance App Catalog by either app ID or URL.
  - Added `POST /apps/app` to submis an app for analysis in the 3rd-Party App Governance Sandbox.
  - Added `GET /apps/search` to search for an app by name. Any app whose name contains the search term (appName) is returned.
  - Added `GET /app_views/list` to retrieve the list of custom views that you have configured in the 3rd-Party App Governance.
  - Added `GET /app_views/{appViewId}/apps` to retrieves all assets (i.e., apps) that are related to a specified argument (i.e., custom view).

ZIA Admin Role Endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /adminRoles/{roleId}` Retrieves the admin role based on the specified ID
    - Added `GET /adminRoles/lite` Retrieves a name and ID dictionary of all admin roles. The list only includes the name and ID for all admin roles.
    - Added `POST /adminRoles` Adds an admin role.
    - Added `PUT /adminRoles/{roleId}` Updates the admin role based on the specified ID.
    - Added `DELETE /adminRoles/{roleId}` Deletes the admin role based on the specified ID.

ZPA Credential Pool (New)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added new ZPA endpoint:
  - Added `GET /credential-pool` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}/credential` Given Privileged credential pool id gets mapped privileged credential info
  - Added `POST /credential-pool` Adds a new privileged credential pool for the specified customer.
  - Added `PUT /credential-pool/{id}` Updates the existing credential pool for the specified customer.
  - Added `DELETE /credential-pool/{id}` Updates the existing credential pool for the specified customer.

ZWA - Zscaler Workflow Automation (NEW)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added new ZWA endpoint:
  - Added `GET /dlp/v1/incidents/transactions/{transactionId}` Gets the list of all DLP incidents associated with the transaction ID
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}` Gets the DLP incident details based on the incident ID.
  - Added `DELETE /dlp/v1/incidents/{dlpIncidentId}` Deletes the DLP incident for the specified incident ID.
  - Added `GET /dlp/v1/incidents{dlpIncidentId}/change-history` Gets the details of updates made to an incident based on the given ID and timeline.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/tickets` Gets the information of the ticket generated for the incident. For example, ticket type, ticket ID, ticket status, etc.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/incident-groups/search` Filters a list of DLP incident groups to which the specified incident ID belongs.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/close` Updates the status of the incident to resolved and closes the incident with a resolution label and a resolution code.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/notes` Adds notes to the incident during updates or status changes.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/labels` Assign lables (a label name and it's associated value) to DLP incidents.
  - Added `POST /dlp/v1/incidents/search` Filters DLP incidents based on the given time range and the field values.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/triggers` Downloads the actual data that triggered the incident.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/evidence` Gets the evidence URL of the incident.

Cloud & Branch Connector - OneAPI Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Cloud & Branch Connector package is now compatible with OneAPI and Legacy API framework. Please refer to README for details.
(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Cloud & Branch Connector package has been renamed from `zcon` to `ztw`

ZTW Policy Management
^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ecRules/ecRdr` Retrieves the list of traffic forwarding rules.
    - Added `PUT /ecRules/ecRdr/{ruleId}` Updates a traffic forwarding rule configuration based on the specified ID.
    - Added `POST /ecRules/ecRdr` Creates a new traffic forwarding rule.
    - Added `GET /ecRules/ecRdr/count` Retrieves the count of traffic forwarding rules available in the Cloud & Branch Connector Admin Portal.

ZTW Policy Resources
^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ipSourceGroups` Retrieves the list of source IP groups.
    - Added `GET /ipSourceGroups/lite` Retrieves the list of source IP groups. This request retrieves basic information about the source IP groups, such as name and ID. For extensive details, use the GET /ipSourceGroups request.
    - Added `POST /ipSourceGroups` Adds a new custom source IP group.
    - Added `DELETE /ipSourceGroups/{ipGroupId}` Deletes a source IP group based on the specified ID.
    - Added `GET /ipDestinationGroups` Retrieves the list of destination IP groups.
    - Added `GET /ipDestinationGroups/lite` Retrieves the list of destination IP groups. This request retrieves basic information about the destination IP groups, ID, name, and type. For extensive details, use the GET /ipDestinationGroups request.
    - Added `POST /ipDestinationGroups` Adds a new custom destination IP group.
    - Added `DELETE /ipDestinationGroups/{ipGroupId}` Deletes the destination IP group based on the specified ID. Default destination groups that are automatically created cannot be deleted.
    - Added `GET /ipGroups` Retrieves the list of IP pools.
    - Added `GET /ipGroups/lite` Retrieves the list of IP pools. This request retrieves basic information about the IP pools, such as name and ID. For extensive details, use the GET /ipGroups request.
    - Added `POST /ipGroups` Adds a new custom IP pool.
    - Added `DELETE /ipGroups/{ipGroupId}` Deletes an IP pool based on the specified ID.
    - Added `GET /networkServices` Retrieves the list of all network services. The search parameters find matching values within the name or description attributes.
    - Added `POST /networkServices` Creates a new network service.
    - Added `PUT /networkServices/{serviceId}` Updates the network service information for the specified service ID.
    - Added `DELETE /networkServices/{serviceId}` Deletes the network service for the specified ID.
    - Added `GET /networkServicesGroups` Retrieves the list of network service groups.
    - Added `GET /zpaResources/applicationSegments` Retrieves the list of ZPA application segments that can be configured in traffic forwarding rule criteria.

1.0.1 (April, 22 2025) - BREAKING CHANGES
-----------------------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**


Zscaler OneAPI Support
-----------------------

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_): Added support for (`OneAPI <https://help.zscaler.com/zidentity/what-zidentity>`_) Oauth2 authentication support through (`Zidentity <https://help.zscaler.com/zidentity/what-zidentity>`_)

**NOTES**
  - Starting at v1.0.0 version this SDK provides dual API client functionality and is backwards compatible with the legacy Zscaler API framework.
  - The new OneAPI framework is compatible only with the following products `ZCC/ZIA/ZPA`.
  - The following products `ZTW` - Cloud Connector and `ZDX` and Zscaler Digital Experience, authentication methods remain unnaffected.
  - The package `ZCON` (Zscaler Cloud and Branch Connector) has been renamed to `ZTW`
  - The following products `ZWA` - Zscaler Workflow Automation authentication methods remain unnaffected.

Refer to the (`README <hhttps://github.com/zscaler/zscaler-sdk-python/blob/master/README.md>`_) page for details on client instantiation, and authentication requirements on each individual product.

**WARNING**: Attention Government customers. OneAPI and Zidentity is not currently supported for the following ZIA clouds: `zscalergov` and `zscalerten` or ZPA `GOV`, and `GOVUS`. 
See the Zscaler Legacy API Framework section in the (`README Docs <https://zscaler-sdk-python.readthedocs.io/en/latest/index.html>`_) for more information on how authenticate to these environments using the built-in Legacy API method.

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_): All API clients now support Config Setter object `ZCC/ZTW/ZDX/ZIA/ZPA/ZWA`

ZCC New Endpoints
^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZCC API Endpoints:
  - Added `GET /downloadServiceStatus` to download service status for all devices.
  - Added `GET /getDeviceCleanupInfo` to retrieve device cleanup information.
  - Added `PUT /setDeviceCleanupInfo` to cleanup device information.
  - Added `GET /getDeviceDetails` to retrieve device detailed information.
  - Added `GET /getAdminUsers` to retrieve mobile portal admin user.
  - Added `PUT /editAdminUser` to update mobile portal admin user.
  - Added `GET /getAdminUsersSyncInfo` to retrieve mobile portal admin user sync information.
  - Added `POST /syncZiaZdxAdminUsers` to retrieve mobile portal admin users ZIA and ZDX sync information.
  - Added `POST /syncZpaAdminUsers` to retrieve mobile portal admin users ZPA sync information.
  - Added `GET /getAdminRoles` to retrieve mobile portal admin roles.
  - Added `GET /getCompanyInfo` to retrieve company information.
  - Added `GET /getZdxGroupEntitlements` to retrieve ZDX Group entitlement enablement.
  - Added `PUT /updateZdxGroupEntitlement` to retrieve ZDX Group entitlement enablement.
  - Added `GET /updateZpaGroupEntitlement` to retrieve ZPA Group entitlement enablement.
  - Added `GET /web/policy/listByCompany` to retrieve Web Policy By Company ID.
  - Added `PUT /web/policy/activate` to activate mobile portal web policy
  - Added `PUT /web/policy/edit` to update mobile portal web policy
  - Added `DELETE /web/policy/{policyId}/delete` to delete mobile portal web policy.
  - Added `GET /webAppService/listByCompany` to retrieve Web App Service information By Company ID.
  - Added `GET /webFailOpenPolicy/listByCompany` to retrieve web Fail Open Policy information By Company ID.
  - Added `PUT /webFailOpenPolicy/edit` to update mobile portal web Fail Open Policy.
  - Added `GET /webForwardingProfile/listByCompany` to retrieve Web Forwarding Profile information By Company ID.
  - Added `POST /webForwardingProfile/edit` to create a Web Forwarding Profile.
  - Added `DELETE /webForwardingProfile/{profileId}/delete` to delete Web Forwarding Profile.
  - Added `GET /webTrustedNetwork/listByCompany` to retrieve multiple Web Trusted Network information By Company ID.
  - Added `POST /webTrustedNetwork/edit` to create Web Trusted Network resource.
  - Added `PUT /webTrustedNetwork/edit` to update Web Trusted Network resource.
  - Added `DELETE /webTrustedNetwork/{networkId}/delete` to delete Web Trusted Network resource.
  - Added `GET /getWebPrivacyInfo` to retrieve Web Privacy Info.
  - Added `GET /setWebPrivacyInfo` to update Web Privacy Info.

ZIA Sandbox Submission - BREAKING CHANGES
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Authentication to Zscaler Sandbox now use the following attributes during client instantiation.
 - `sandboxToken` - Can also be sourced from the `ZSCALER_SANDBOX_TOKEN` environment variable.
 - `sandboxCloud` - Can also be sourced from the `ZSCALER_SANDBOX_CLOUD` environment variable.

**NOTE** The previous `ZIA_SANDBOX_TOKEN` has been deprecated.

ZIA Sandbox Rules
^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /sandboxRules` to retrieve the list of all Sandbox policy rules.
  - Added `GET /sandboxRules/{ruleId}` to retrieve the Sandbox policy rule information based on the specified ID.
  - Added `POST /sandboxRules` to add a Sandbox policy rule.
  - Added `PUT /sandboxRules/{ruleId}` to update the Sandbox policy rule configuration for the specified ID.
  - Added `DELETE /sandboxRules/{ruleId}` to delete the Sandbox policy rule based on the specified ID.

ZIA DNS Control Rules
^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallDnsRules` to retrieve the list of all DNS Control policy rules.
  - Added `GET /firewallDnsRules/{ruleId}` to retrieve the DNS Control policy rule information based on the specified ID.
  - Added `POST /firewallDnsRules` to add a DNS Control policy rules.
  - Added `PUT /firewallDnsRules/{ruleId}` to update the DNS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallDnsRules/{ruleId}` to delete the DNS Control policy rule based on the specified ID.

ZIA IPS Control Rules
^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallIpsRules` to retrieve the list of all IPS Control policy rules.
  - Added `GET /firewallIpsRules/{ruleId}` to retrieve the IPS Control policy rule information based on the specified ID.
  - Added `POST /firewallIpsRules` to add a IPS Control policy rule.
  - Added `PUT /firewallIpsRules/{ruleId}` to update the IPS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallIpsRules/{ruleId}` to delete the IPS Control policy rule based on the specified ID.

ZIA File Type Control Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /fileTypeRules` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/lite` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/{ruleId}` to retrieve the File Type Control policy rule information based on the specified ID.
  - Added `POST /fileTypeRules` to add a File Type Control policy rule.
  - Added `PUT /fileTypeRules/{ruleId}` to update the File Type Control policy rule configuration for the specified ID.
  - Added `DELETE /fileTypeRules/{ruleId}` to delete the File Type Control policy rule based on the specified ID.

ZIA Forwarding Control Policy - Proxy Gateways
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /proxyGateways` to retrieve the proxy gateway information.
  - Added `GET /proxyGateways/lite` to retrieve the name and ID of the proxy.

ZIA Cloud Nanolog Streaming Service (NSS)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /nssFeeds` to retrieve the cloud NSS feeds.
  - Added `GET /nssFeeds/{feedId}` to retrieve information about cloud NSS feed based on the specified ID.
  - Added `POST /nssFeeds` to add a new cloud NSS feed.
  - Added `PUT /nssFeeds/{feedId}` to update cloud NSS feed configuration based on the specified ID.
  - Added `DELETE /nssFeeds/{feedId}` to delete cloud NSS feed configuration based on the specified ID.
  - Added `GET /nssFeeds/feedOutputDefaults` to retrieve the default cloud NSS feed output format for different log types.
  - Added `GET /nssFeeds/testConnectivity/{feedId}` to test the connectivity of cloud NSS feed based on the specified ID
  - Added `POST /nssFeeds/validateFeedFormat` to validates the cloud NSS feed format and returns the validation result

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/advancedThreatSettings` to retrieve the advanced threat configuration settings.
  - Added `PUT /cyberThreatProtection/advancedThreatSettings` to update the advanced threat configuration settings.
  - Added `GET /cyberThreatProtection/maliciousUrls` to retrieve the malicious URLs added to the denylist in the Advanced Threat Protection (ATP) policy
  - Added `PUT /cyberThreatProtection/maliciousUrls` to updates the malicious URLs added to the denylist in ATP policy
  - Added `GET /cyberThreatProtection/securityExceptions` to retrieves information about the security exceptions configured for the ATP policy
  - Added `PUT /cyberThreatProtection/securityExceptions` to update security exceptions for the ATP policy

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/atpMalwareInspection` to retrieve the traffic inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareInspection` to update the traffic inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/atpMalwareProtocols` to retrieve the protocol inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareProtocols` to update the protocol inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/malwareSettings` to retrieve the malware protection policy configuration details
  - Added `PUT /cyberThreatProtection/malwareSettings` to update the malware protection policy configuration details.
  - Added `GET /cyberThreatProtection/malwarePolicy` to retrieve information about the security exceptions configured for the Malware Protection policy
  - Added `PUT /cyberThreatProtection/malwarePolicy` to update security exceptions for the Malware Protection policy.

ZIA URL & Cloud App Control Policy Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedUrlFilterAndCloudAppSettings` to retrieve information about URL and Cloud App Control advanced policy settings
  - Added `PUT /advancedUrlFilterAndCloudAppSettings` to update the URL and Cloud App Control advanced policy settings

ZIA Authentication Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /authSettings` to retrieve the organization's default authentication settings information, including authentication profile and Kerberos authentication information.
  - Added `GET /authSettings/lite` to retrieve organization's default authentication settings information.
  - Added `PUT /authSettings` to update the organization's default authentication settings information.

ZIA Advanced Settings
^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedSettings` to retrieve information about the advanced settings.
  - Added `PUT /advancedSettings` to update the advanced settings configuration.

ZIA Cloud Applications
^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cloudApplications/policy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the DLP rules, Cloud App Control rules, Advanced Settings, Bandwidth Classes, and File Type Control rules.
  - Added `GET /cloudApplications/sslPolicy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the SSL Inspection rules.

ZIA Shadow IT Report
^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
- Added `PUT /cloudApplications/bulkUpdate` To Update application status and tag information for predefined or custom cloud applications based on the IDs specified
- Added `GET /cloudApplications/lite` Gets the list of predefined and custom cloud applications
- Added `GET /customTags` Gets the list of custom tags available to assign to cloud applications
- Added `POST /shadowIT/applications/export` Export the Shadow IT Report (in CSV format) for the cloud applications recognized by Zscaler based on their usage in your organization.
- Added `POST /shadowIT/applications/{entity}/exportCsv` Export the Shadow IT Report (in CSV format) for the list of users or known locations identified with using the cloud applications specified in the request.

ZIA Remote Assistance Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /remoteAssistance` to retrieve information about the Remote Assistance option.
  - Added `PUT /remoteAssistance` to update information about the Remote Assistance option. Using this option, you can allow Zscaler Support to access your organization's ZIA Admin Portal for a specified time period to troubleshoot issues.

ZIA Organization Details
^^^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /orgInformation` to retrieve detailed organization information, including headquarter location, geolocation, address, and contact details.
  - Added `GET /orgInformation/lite` to retrieve minimal organization information.
  - Added `GET /subscriptions` to retrieve information about the list of subscriptions enabled for your tenant. Subscriptions define the various features and levels of functionality that are available to your organization.

ZIA End User Notification
^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /eun` to retrieve information browser-based end user notification (EUN) configuration details.
  - Added `PUT /eun` to update the browser-based end user notification (EUN) configuration details.

ZIA Admin Audit Logs
^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /auditlogEntryReport` to retrieve the status of a request for an audit log report.
  - Added `POST /auditlogEntryReport` to create an audit log report for the specified time period and saves it as a CSV file.
  - Added `DELETE /auditlogEntryReport` to cancel the request to create an audit log report.
  - Added `GET /auditlogEntryReport/download` to download the most recently created audit log report.

ZIA Extranets
^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /extranet` to retrieve the list of extranets configured for the organization
  - Added `GET /extranet/lite` Retrieves the name-ID pairs of all extranets configured for an organization
  - Added `GET /extranet/{Id}` Retrieves information about an extranet based on the specified ID.
  - Added `POST /extranet` Adds a new extranet for the organization.
  - Added `PUT /extranet/{Id}` Updates an extranet based on the specified ID
  - Added `DELETE /extranet/{Id}` Deletes an extranet based on the specified ID

ZIA IOT Endpoint
^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA IOT API Endpoints:
  - Added `GET /iotDiscovery/deviceTypes` Retrieve the mapping between device type universally unique identifier (UUID) values and the device type names for all the device types supported by the Zscaler AI/ML.
  - Added `GET /iotDiscovery/categories` Retrieve the mapping between the device category universally unique identifier (UUID) values and the category names for all the device categories supported by the Zscaler AI/ML. The parent of device category is device type.
  - Added `GET /iotDiscovery/classifications` Retrieve the mapping between the device classification universally unique identifier (UUID) values and the classification names for all the device classifications supported by Zscaler AI/ML. The parent of device classification is device category.
  - Added `GET /iotDiscovery/deviceList` Retrieve a list of discovered devices with the following key contexts, IP address, location, ML auto-label, classification, category, and type.

ZIA 3rd-Party App Governance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /apps/app` to search the 3rd-Party App Governance App Catalog by either app ID or URL.
  - Added `POST /apps/app` to submis an app for analysis in the 3rd-Party App Governance Sandbox.
  - Added `GET /apps/search` to search for an app by name. Any app whose name contains the search term (appName) is returned.
  - Added `GET /app_views/list` to retrieve the list of custom views that you have configured in the 3rd-Party App Governance.
  - Added `GET /app_views/{appViewId}/apps` to retrieves all assets (i.e., apps) that are related to a specified argument (i.e., custom view).

ZIA Admin Role Endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /adminRoles/{roleId}` Retrieves the admin role based on the specified ID
    - Added `GET /adminRoles/lite` Retrieves a name and ID dictionary of all admin roles. The list only includes the name and ID for all admin roles.
    - Added `POST /adminRoles` Adds an admin role.
    - Added `PUT /adminRoles/{roleId}` Updates the admin role based on the specified ID.
    - Added `DELETE /adminRoles/{roleId}` Deletes the admin role based on the specified ID.

ZPA Credential Pool (New)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added new ZPA endpoint:
  - Added `GET /credential-pool` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}/credential` Given Privileged credential pool id gets mapped privileged credential info
  - Added `POST /credential-pool` Adds a new privileged credential pool for the specified customer.
  - Added `PUT /credential-pool/{id}` Updates the existing credential pool for the specified customer.
  - Added `DELETE /credential-pool/{id}` Updates the existing credential pool for the specified customer.

ZWA - Zscaler Workflow Automation (NEW)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added new ZWA endpoint:
  - Added `GET /dlp/v1/incidents/transactions/{transactionId}` Gets the list of all DLP incidents associated with the transaction ID
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}` Gets the DLP incident details based on the incident ID.
  - Added `DELETE /dlp/v1/incidents/{dlpIncidentId}` Deletes the DLP incident for the specified incident ID.
  - Added `GET /dlp/v1/incidents{dlpIncidentId}/change-history` Gets the details of updates made to an incident based on the given ID and timeline.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/tickets` Gets the information of the ticket generated for the incident. For example, ticket type, ticket ID, ticket status, etc.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/incident-groups/search` Filters a list of DLP incident groups to which the specified incident ID belongs.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/close` Updates the status of the incident to resolved and closes the incident with a resolution label and a resolution code.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/notes` Adds notes to the incident during updates or status changes.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/labels` Assign lables (a label name and it's associated value) to DLP incidents.
  - Added `POST /dlp/v1/incidents/search` Filters DLP incidents based on the given time range and the field values.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/triggers` Downloads the actual data that triggered the incident.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/evidence` Gets the evidence URL of the incident.

Cloud & Branch Connector - OneAPI Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Cloud & Branch Connector package is now compatible with OneAPI and Legacy API framework. Please refer to README for details.
(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Cloud & Branch Connector package has been renamed from `zcon` to `ztw`

ZTW Policy Management
^^^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ecRules/ecRdr` Retrieves the list of traffic forwarding rules.
    - Added `PUT /ecRules/ecRdr/{ruleId}` Updates a traffic forwarding rule configuration based on the specified ID.
    - Added `POST /ecRules/ecRdr` Creates a new traffic forwarding rule.
    - Added `GET /ecRules/ecRdr/count` Retrieves the count of traffic forwarding rules available in the Cloud & Branch Connector Admin Portal.

ZTW Policy Resources
^^^^^^^^^^^^^^^^^^^^^

(`#259 <https://github.com/zscaler/zscaler-sdk-python/pull/259>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ipSourceGroups` Retrieves the list of source IP groups.
    - Added `GET /ipSourceGroups/lite` Retrieves the list of source IP groups. This request retrieves basic information about the source IP groups, such as name and ID. For extensive details, use the GET /ipSourceGroups request.
    - Added `POST /ipSourceGroups` Adds a new custom source IP group.
    - Added `DELETE /ipSourceGroups/{ipGroupId}` Deletes a source IP group based on the specified ID.
    - Added `GET /ipDestinationGroups` Retrieves the list of destination IP groups.
    - Added `GET /ipDestinationGroups/lite` Retrieves the list of destination IP groups. This request retrieves basic information about the destination IP groups, ID, name, and type. For extensive details, use the GET /ipDestinationGroups request.
    - Added `POST /ipDestinationGroups` Adds a new custom destination IP group.
    - Added `DELETE /ipDestinationGroups/{ipGroupId}` Deletes the destination IP group based on the specified ID. Default destination groups that are automatically created cannot be deleted.
    - Added `GET /ipGroups` Retrieves the list of IP pools.
    - Added `GET /ipGroups/lite` Retrieves the list of IP pools. This request retrieves basic information about the IP pools, such as name and ID. For extensive details, use the GET /ipGroups request.
    - Added `POST /ipGroups` Adds a new custom IP pool.
    - Added `DELETE /ipGroups/{ipGroupId}` Deletes an IP pool based on the specified ID.
    - Added `GET /networkServices` Retrieves the list of all network services. The search parameters find matching values within the name or description attributes.
    - Added `POST /networkServices` Creates a new network service.
    - Added `PUT /networkServices/{serviceId}` Updates the network service information for the specified service ID.
    - Added `DELETE /networkServices/{serviceId}` Deletes the network service for the specified ID.
    - Added `GET /networkServicesGroups` Retrieves the list of network service groups.
    - Added `GET /zpaResources/applicationSegments` Retrieves the list of ZPA application segments that can be configured in traffic forwarding rule criteria.

1.0.1 (April, 22 2025) - BREAKING CHANGES
-----------------------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**


Zscaler OneAPI Support
-----------------------

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_): Added support for (`OneAPI <https://help.zscaler.com/zidentity/what-zidentity>`_) Oauth2 authentication support through (`Zidentity <https://help.zscaler.com/zidentity/what-zidentity>`_)

**NOTES**
  - Starting at v1.0.0 version this SDK provides dual API client functionality and is backwards compatible with the legacy Zscaler API framework.
  - The new OneAPI framework is compatible only with the following products `ZCC/ZIA/ZPA`.
  - The following products `ZTW` - Cloud Connector and `ZDX` and Zscaler Digital Experience, authentication methods remain unnaffected.
  - The package `ZCON` (Zscaler Cloud and Branch Connector) has been renamed to `ZTW`
  - The following products `ZWA` - Zscaler Workflow Automation authentication methods remain unnaffected.

Refer to the (`README <hhttps://github.com/zscaler/zscaler-sdk-python/blob/master/README.md>`_) page for details on client instantiation, and authentication requirements on each individual product.

**WARNING**: Attention Government customers. OneAPI and Zidentity is not currently supported for the following ZIA clouds: `zscalergov` and `zscalerten` or ZPA `GOV`, and `GOVUS`. 
See the Zscaler Legacy API Framework section in the (`README Docs <https://zscaler-sdk-python.readthedocs.io/en/latest/index.html>`_) for more information on how authenticate to these environments using the built-in Legacy API method.

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_): All API clients now support Config Setter object `ZCC/ZTW/ZDX/ZIA/ZPA/ZWA`

ZCC New Endpoints
^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZCC API Endpoints:
  - Added `GET /downloadServiceStatus` to download service status for all devices.
  - Added `GET /getDeviceCleanupInfo` to retrieve device cleanup information.
  - Added `PUT /setDeviceCleanupInfo` to cleanup device information.
  - Added `GET /getDeviceDetails` to retrieve device detailed information.
  - Added `GET /getAdminUsers` to retrieve mobile portal admin user.
  - Added `PUT /editAdminUser` to update mobile portal admin user.
  - Added `GET /getAdminUsersSyncInfo` to retrieve mobile portal admin user sync information.
  - Added `POST /syncZiaZdxAdminUsers` to retrieve mobile portal admin users ZIA and ZDX sync information.
  - Added `POST /syncZpaAdminUsers` to retrieve mobile portal admin users ZPA sync information.
  - Added `GET /getAdminRoles` to retrieve mobile portal admin roles.
  - Added `GET /getCompanyInfo` to retrieve company information.
  - Added `GET /getZdxGroupEntitlements` to retrieve ZDX Group entitlement enablement.
  - Added `PUT /updateZdxGroupEntitlement` to retrieve ZDX Group entitlement enablement.
  - Added `GET /updateZpaGroupEntitlement` to retrieve ZPA Group entitlement enablement.
  - Added `GET /web/policy/listByCompany` to retrieve Web Policy By Company ID.
  - Added `PUT /web/policy/activate` to activate mobile portal web policy
  - Added `PUT /web/policy/edit` to update mobile portal web policy
  - Added `DELETE /web/policy/{policyId}/delete` to delete mobile portal web policy.
  - Added `GET /webAppService/listByCompany` to retrieve Web App Service information By Company ID.
  - Added `GET /webFailOpenPolicy/listByCompany` to retrieve web Fail Open Policy information By Company ID.
  - Added `PUT /webFailOpenPolicy/edit` to update mobile portal web Fail Open Policy.
  - Added `GET /webForwardingProfile/listByCompany` to retrieve Web Forwarding Profile information By Company ID.
  - Added `POST /webForwardingProfile/edit` to create a Web Forwarding Profile.
  - Added `DELETE /webForwardingProfile/{profileId}/delete` to delete Web Forwarding Profile.
  - Added `GET /webTrustedNetwork/listByCompany` to retrieve multiple Web Trusted Network information By Company ID.
  - Added `POST /webTrustedNetwork/edit` to create Web Trusted Network resource.
  - Added `PUT /webTrustedNetwork/edit` to update Web Trusted Network resource.
  - Added `DELETE /webTrustedNetwork/{networkId}/delete` to delete Web Trusted Network resource.
  - Added `GET /getWebPrivacyInfo` to retrieve Web Privacy Info.
  - Added `GET /setWebPrivacyInfo` to update Web Privacy Info.

ZIA Sandbox Submission - BREAKING CHANGES
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Authentication to Zscaler Sandbox now use the following attributes during client instantiation.
 - `sandboxToken` - Can also be sourced from the `ZSCALER_SANDBOX_TOKEN` environment variable.
 - `sandboxCloud` - Can also be sourced from the `ZSCALER_SANDBOX_CLOUD` environment variable.

**NOTE** The previous `ZIA_SANDBOX_TOKEN` has been deprecated.

ZIA Sandbox Rules
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /sandboxRules` to retrieve the list of all Sandbox policy rules.
  - Added `GET /sandboxRules/{ruleId}` to retrieve the Sandbox policy rule information based on the specified ID.
  - Added `POST /sandboxRules` to add a Sandbox policy rule.
  - Added `PUT /sandboxRules/{ruleId}` to update the Sandbox policy rule configuration for the specified ID.
  - Added `DELETE /sandboxRules/{ruleId}` to delete the Sandbox policy rule based on the specified ID.

ZIA DNS Control Rules
^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallDnsRules` to retrieve the list of all DNS Control policy rules.
  - Added `GET /firewallDnsRules/{ruleId}` to retrieve the DNS Control policy rule information based on the specified ID.
  - Added `POST /firewallDnsRules` to add a DNS Control policy rules.
  - Added `PUT /firewallDnsRules/{ruleId}` to update the DNS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallDnsRules/{ruleId}` to delete the DNS Control policy rule based on the specified ID.

ZIA IPS Control Rules
^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallIpsRules` to retrieve the list of all IPS Control policy rules.
  - Added `GET /firewallIpsRules/{ruleId}` to retrieve the IPS Control policy rule information based on the specified ID.
  - Added `POST /firewallIpsRules` to add a IPS Control policy rule.
  - Added `PUT /firewallIpsRules/{ruleId}` to update the IPS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallIpsRules/{ruleId}` to delete the IPS Control policy rule based on the specified ID.

ZIA File Type Control Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /fileTypeRules` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/lite` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/{ruleId}` to retrieve the File Type Control policy rule information based on the specified ID.
  - Added `POST /fileTypeRules` to add a File Type Control policy rule.
  - Added `PUT /fileTypeRules/{ruleId}` to update the File Type Control policy rule configuration for the specified ID.
  - Added `DELETE /fileTypeRules/{ruleId}` to delete the File Type Control policy rule based on the specified ID.

ZIA Forwarding Control Policy - Proxy Gateways
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /proxyGateways` to retrieve the proxy gateway information.
  - Added `GET /proxyGateways/lite` to retrieve the name and ID of the proxy.

ZIA Cloud Nanolog Streaming Service (NSS)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /nssFeeds` to retrieve the cloud NSS feeds.
  - Added `GET /nssFeeds/{feedId}` to retrieve information about cloud NSS feed based on the specified ID.
  - Added `POST /nssFeeds` to add a new cloud NSS feed.
  - Added `PUT /nssFeeds/{feedId}` to update cloud NSS feed configuration based on the specified ID.
  - Added `DELETE /nssFeeds/{feedId}` to delete cloud NSS feed configuration based on the specified ID.
  - Added `GET /nssFeeds/feedOutputDefaults` to retrieve the default cloud NSS feed output format for different log types.
  - Added `GET /nssFeeds/testConnectivity/{feedId}` to test the connectivity of cloud NSS feed based on the specified ID
  - Added `POST /nssFeeds/validateFeedFormat` to validates the cloud NSS feed format and returns the validation result

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/advancedThreatSettings` to retrieve the advanced threat configuration settings.
  - Added `PUT /cyberThreatProtection/advancedThreatSettings` to update the advanced threat configuration settings.
  - Added `GET /cyberThreatProtection/maliciousUrls` to retrieve the malicious URLs added to the denylist in the Advanced Threat Protection (ATP) policy
  - Added `PUT /cyberThreatProtection/maliciousUrls` to updates the malicious URLs added to the denylist in ATP policy
  - Added `GET /cyberThreatProtection/securityExceptions` to retrieves information about the security exceptions configured for the ATP policy
  - Added `PUT /cyberThreatProtection/securityExceptions` to update security exceptions for the ATP policy

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/atpMalwareInspection` to retrieve the traffic inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareInspection` to update the traffic inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/atpMalwareProtocols` to retrieve the protocol inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareProtocols` to update the protocol inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/malwareSettings` to retrieve the malware protection policy configuration details
  - Added `PUT /cyberThreatProtection/malwareSettings` to update the malware protection policy configuration details.
  - Added `GET /cyberThreatProtection/malwarePolicy` to retrieve information about the security exceptions configured for the Malware Protection policy
  - Added `PUT /cyberThreatProtection/malwarePolicy` to update security exceptions for the Malware Protection policy.

ZIA URL & Cloud App Control Policy Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedUrlFilterAndCloudAppSettings` to retrieve information about URL and Cloud App Control advanced policy settings
  - Added `PUT /advancedUrlFilterAndCloudAppSettings` to update the URL and Cloud App Control advanced policy settings

ZIA Authentication Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /authSettings` to retrieve the organization's default authentication settings information, including authentication profile and Kerberos authentication information.
  - Added `GET /authSettings/lite` to retrieve organization's default authentication settings information.
  - Added `PUT /authSettings` to update the organization's default authentication settings information.

ZIA Advanced Settings
^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedSettings` to retrieve information about the advanced settings.
  - Added `PUT /advancedSettings` to update the advanced settings configuration.

ZIA Cloud Applications
^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cloudApplications/policy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the DLP rules, Cloud App Control rules, Advanced Settings, Bandwidth Classes, and File Type Control rules.
  - Added `GET /cloudApplications/sslPolicy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the SSL Inspection rules.

ZIA Shadow IT Report
^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
- Added `PUT /cloudApplications/bulkUpdate` To Update application status and tag information for predefined or custom cloud applications based on the IDs specified
- Added `GET /cloudApplications/lite` Gets the list of predefined and custom cloud applications
- Added `GET /customTags` Gets the list of custom tags available to assign to cloud applications
- Added `POST /shadowIT/applications/export` Export the Shadow IT Report (in CSV format) for the cloud applications recognized by Zscaler based on their usage in your organization.
- Added `POST /shadowIT/applications/{entity}/exportCsv` Export the Shadow IT Report (in CSV format) for the list of users or known locations identified with using the cloud applications specified in the request.

ZIA Remote Assistance Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /remoteAssistance` to retrieve information about the Remote Assistance option.
  - Added `PUT /remoteAssistance` to update information about the Remote Assistance option. Using this option, you can allow Zscaler Support to access your organization's ZIA Admin Portal for a specified time period to troubleshoot issues.

ZIA Organization Details
^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /orgInformation` to retrieve detailed organization information, including headquarter location, geolocation, address, and contact details.
  - Added `GET /orgInformation/lite` to retrieve minimal organization information.
  - Added `GET /subscriptions` to retrieve information about the list of subscriptions enabled for your tenant. Subscriptions define the various features and levels of functionality that are available to your organization.

ZIA End User Notification
^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /eun` to retrieve information browser-based end user notification (EUN) configuration details.
  - Added `PUT /eun` to update the browser-based end user notification (EUN) configuration details.

ZIA Admin Audit Logs
^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /auditlogEntryReport` to retrieve the status of a request for an audit log report.
  - Added `POST /auditlogEntryReport` to create an audit log report for the specified time period and saves it as a CSV file.
  - Added `DELETE /auditlogEntryReport` to cancel the request to create an audit log report.
  - Added `GET /auditlogEntryReport/download` to download the most recently created audit log report.

ZIA Extranets
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /extranet` to retrieve the list of extranets configured for the organization
  - Added `GET /extranet/lite` Retrieves the name-ID pairs of all extranets configured for an organization
  - Added `GET /extranet/{Id}` Retrieves information about an extranet based on the specified ID.
  - Added `POST /extranet` Adds a new extranet for the organization.
  - Added `PUT /extranet/{Id}` Updates an extranet based on the specified ID
  - Added `DELETE /extranet/{Id}` Deletes an extranet based on the specified ID

ZIA IOT Endpoint
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA IOT API Endpoints:
  - Added `GET /iotDiscovery/deviceTypes` Retrieve the mapping between device type universally unique identifier (UUID) values and the device type names for all the device types supported by the Zscaler AI/ML.
  - Added `GET /iotDiscovery/categories` Retrieve the mapping between the device category universally unique identifier (UUID) values and the category names for all the device categories supported by the Zscaler AI/ML. The parent of device category is device type.
  - Added `GET /iotDiscovery/classifications` Retrieve the mapping between the device classification universally unique identifier (UUID) values and the classification names for all the device classifications supported by Zscaler AI/ML. The parent of device classification is device category.
  - Added `GET /iotDiscovery/deviceList` Retrieve a list of discovered devices with the following key contexts, IP address, location, ML auto-label, classification, category, and type.

ZIA 3rd-Party App Governance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /apps/app` to search the 3rd-Party App Governance App Catalog by either app ID or URL.
  - Added `POST /apps/app` to submis an app for analysis in the 3rd-Party App Governance Sandbox.
  - Added `GET /apps/search` to search for an app by name. Any app whose name contains the search term (appName) is returned.
  - Added `GET /app_views/list` to retrieve the list of custom views that you have configured in the 3rd-Party App Governance.
  - Added `GET /app_views/{appViewId}/apps` to retrieves all assets (i.e., apps) that are related to a specified argument (i.e., custom view).

ZIA Admin Role Endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /adminRoles/{roleId}` Retrieves the admin role based on the specified ID
    - Added `GET /adminRoles/lite` Retrieves a name and ID dictionary of all admin roles. The list only includes the name and ID for all admin roles.
    - Added `POST /adminRoles` Adds an admin role.
    - Added `PUT /adminRoles/{roleId}` Updates the admin role based on the specified ID.
    - Added `DELETE /adminRoles/{roleId}` Deletes the admin role based on the specified ID.

ZPA Credential Pool (New)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added new ZPA endpoint:
  - Added `GET /credential-pool` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}/credential` Given Privileged credential pool id gets mapped privileged credential info
  - Added `POST /credential-pool` Adds a new privileged credential pool for the specified customer.
  - Added `PUT /credential-pool/{id}` Updates the existing credential pool for the specified customer.
  - Added `DELETE /credential-pool/{id}` Updates the existing credential pool for the specified customer.

ZWA - Zscaler Workflow Automation (NEW)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added new ZWA endpoint:
  - Added `GET /dlp/v1/incidents/transactions/{transactionId}` Gets the list of all DLP incidents associated with the transaction ID
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}` Gets the DLP incident details based on the incident ID.
  - Added `DELETE /dlp/v1/incidents/{dlpIncidentId}` Deletes the DLP incident for the specified incident ID.
  - Added `GET /dlp/v1/incidents{dlpIncidentId}/change-history` Gets the details of updates made to an incident based on the given ID and timeline.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/tickets` Gets the information of the ticket generated for the incident. For example, ticket type, ticket ID, ticket status, etc.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/incident-groups/search` Filters a list of DLP incident groups to which the specified incident ID belongs.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/close` Updates the status of the incident to resolved and closes the incident with a resolution label and a resolution code.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/notes` Adds notes to the incident during updates or status changes.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/labels` Assign lables (a label name and it's associated value) to DLP incidents.
  - Added `POST /dlp/v1/incidents/search` Filters DLP incidents based on the given time range and the field values.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/triggers` Downloads the actual data that triggered the incident.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/evidence` Gets the evidence URL of the incident.

Cloud & Branch Connector - OneAPI Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Cloud & Branch Connector package is now compatible with OneAPI and Legacy API framework. Please refer to README for details.
(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Cloud & Branch Connector package has been renamed from `zcon` to `ztw`

ZTW Policy Management
^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ecRules/ecRdr` Retrieves the list of traffic forwarding rules.
    - Added `PUT /ecRules/ecRdr/{ruleId}` Updates a traffic forwarding rule configuration based on the specified ID.
    - Added `POST /ecRules/ecRdr` Creates a new traffic forwarding rule.
    - Added `GET /ecRules/ecRdr/count` Retrieves the count of traffic forwarding rules available in the Cloud & Branch Connector Admin Portal.

ZTW Policy Resources
^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ipSourceGroups` Retrieves the list of source IP groups.
    - Added `GET /ipSourceGroups/lite` Retrieves the list of source IP groups. This request retrieves basic information about the source IP groups, such as name and ID. For extensive details, use the GET /ipSourceGroups request.
    - Added `POST /ipSourceGroups` Adds a new custom source IP group.
    - Added `DELETE /ipSourceGroups/{ipGroupId}` Deletes a source IP group based on the specified ID.
    - Added `GET /ipDestinationGroups` Retrieves the list of destination IP groups.
    - Added `GET /ipDestinationGroups/lite` Retrieves the list of destination IP groups. This request retrieves basic information about the destination IP groups, ID, name, and type. For extensive details, use the GET /ipDestinationGroups request.
    - Added `POST /ipDestinationGroups` Adds a new custom destination IP group.
    - Added `DELETE /ipDestinationGroups/{ipGroupId}` Deletes the destination IP group based on the specified ID. Default destination groups that are automatically created cannot be deleted.
    - Added `GET /ipGroups` Retrieves the list of IP pools.
    - Added `GET /ipGroups/lite` Retrieves the list of IP pools. This request retrieves basic information about the IP pools, such as name and ID. For extensive details, use the GET /ipGroups request.
    - Added `POST /ipGroups` Adds a new custom IP pool.
    - Added `DELETE /ipGroups/{ipGroupId}` Deletes an IP pool based on the specified ID.
    - Added `GET /networkServices` Retrieves the list of all network services. The search parameters find matching values within the name or description attributes.
    - Added `POST /networkServices` Creates a new network service.
    - Added `PUT /networkServices/{serviceId}` Updates the network service information for the specified service ID.
    - Added `DELETE /networkServices/{serviceId}` Deletes the network service for the specified ID.
    - Added `GET /networkServicesGroups` Retrieves the list of network service groups.
    - Added `GET /zpaResources/applicationSegments` Retrieves the list of ZPA application segments that can be configured in traffic forwarding rule criteria.

1.0.1 (April, 22 2025) - BREAKING CHANGES
-----------------------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**


Zscaler OneAPI Support
-----------------------

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_): Added support for (`OneAPI <https://help.zscaler.com/zidentity/what-zidentity>`_) Oauth2 authentication support through (`Zidentity <https://help.zscaler.com/zidentity/what-zidentity>`_)

**NOTES**
  - Starting at v1.0.0 version this SDK provides dual API client functionality and is backwards compatible with the legacy Zscaler API framework.
  - The new OneAPI framework is compatible only with the following products `ZCC/ZIA/ZPA`.
  - The following products `ZTW` - Cloud Connector and `ZDX` and Zscaler Digital Experience, authentication methods remain unnaffected.
  - The package `ZCON` (Zscaler Cloud and Branch Connector) has been renamed to `ZTW`
  - The following products `ZWA` - Zscaler Workflow Automation authentication methods remain unnaffected.

Refer to the (`README <hhttps://github.com/zscaler/zscaler-sdk-python/blob/master/README.md>`_) page for details on client instantiation, and authentication requirements on each individual product.

**WARNING**: Attention Government customers. OneAPI and Zidentity is not currently supported for the following ZIA clouds: `zscalergov` and `zscalerten` or ZPA `GOV`, and `GOVUS`. 
See the Zscaler Legacy API Framework section in the (`README Docs <https://zscaler-sdk-python.readthedocs.io/en/latest/index.html>`_) for more information on how authenticate to these environments using the built-in Legacy API method.

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_): All API clients now support Config Setter object `ZCC/ZTW/ZDX/ZIA/ZPA/ZWA`

ZCC New Endpoints
^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZCC API Endpoints:
  - Added `GET /downloadServiceStatus` to download service status for all devices.
  - Added `GET /getDeviceCleanupInfo` to retrieve device cleanup information.
  - Added `PUT /setDeviceCleanupInfo` to cleanup device information.
  - Added `GET /getDeviceDetails` to retrieve device detailed information.
  - Added `GET /getAdminUsers` to retrieve mobile portal admin user.
  - Added `PUT /editAdminUser` to update mobile portal admin user.
  - Added `GET /getAdminUsersSyncInfo` to retrieve mobile portal admin user sync information.
  - Added `POST /syncZiaZdxAdminUsers` to retrieve mobile portal admin users ZIA and ZDX sync information.
  - Added `POST /syncZpaAdminUsers` to retrieve mobile portal admin users ZPA sync information.
  - Added `GET /getAdminRoles` to retrieve mobile portal admin roles.
  - Added `GET /getCompanyInfo` to retrieve company information.
  - Added `GET /getZdxGroupEntitlements` to retrieve ZDX Group entitlement enablement.
  - Added `PUT /updateZdxGroupEntitlement` to retrieve ZDX Group entitlement enablement.
  - Added `GET /updateZpaGroupEntitlement` to retrieve ZPA Group entitlement enablement.
  - Added `GET /web/policy/listByCompany` to retrieve Web Policy By Company ID.
  - Added `PUT /web/policy/activate` to activate mobile portal web policy
  - Added `PUT /web/policy/edit` to update mobile portal web policy
  - Added `DELETE /web/policy/{policyId}/delete` to delete mobile portal web policy.
  - Added `GET /webAppService/listByCompany` to retrieve Web App Service information By Company ID.
  - Added `GET /webFailOpenPolicy/listByCompany` to retrieve web Fail Open Policy information By Company ID.
  - Added `PUT /webFailOpenPolicy/edit` to update mobile portal web Fail Open Policy.
  - Added `GET /webForwardingProfile/listByCompany` to retrieve Web Forwarding Profile information By Company ID.
  - Added `POST /webForwardingProfile/edit` to create a Web Forwarding Profile.
  - Added `DELETE /webForwardingProfile/{profileId}/delete` to delete Web Forwarding Profile.
  - Added `GET /webTrustedNetwork/listByCompany` to retrieve multiple Web Trusted Network information By Company ID.
  - Added `POST /webTrustedNetwork/edit` to create Web Trusted Network resource.
  - Added `PUT /webTrustedNetwork/edit` to update Web Trusted Network resource.
  - Added `DELETE /webTrustedNetwork/{networkId}/delete` to delete Web Trusted Network resource.
  - Added `GET /getWebPrivacyInfo` to retrieve Web Privacy Info.
  - Added `GET /setWebPrivacyInfo` to update Web Privacy Info.

ZIA Sandbox Submission - BREAKING CHANGES
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Authentication to Zscaler Sandbox now use the following attributes during client instantiation.
 - `sandboxToken` - Can also be sourced from the `ZSCALER_SANDBOX_TOKEN` environment variable.
 - `sandboxCloud` - Can also be sourced from the `ZSCALER_SANDBOX_CLOUD` environment variable.

**NOTE** The previous `ZIA_SANDBOX_TOKEN` has been deprecated.

ZIA Sandbox Rules
^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /sandboxRules` to retrieve the list of all Sandbox policy rules.
  - Added `GET /sandboxRules/{ruleId}` to retrieve the Sandbox policy rule information based on the specified ID.
  - Added `POST /sandboxRules` to add a Sandbox policy rule.
  - Added `PUT /sandboxRules/{ruleId}` to update the Sandbox policy rule configuration for the specified ID.
  - Added `DELETE /sandboxRules/{ruleId}` to delete the Sandbox policy rule based on the specified ID.

ZIA DNS Control Rules
^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallDnsRules` to retrieve the list of all DNS Control policy rules.
  - Added `GET /firewallDnsRules/{ruleId}` to retrieve the DNS Control policy rule information based on the specified ID.
  - Added `POST /firewallDnsRules` to add a DNS Control policy rules.
  - Added `PUT /firewallDnsRules/{ruleId}` to update the DNS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallDnsRules/{ruleId}` to delete the DNS Control policy rule based on the specified ID.

ZIA IPS Control Rules
^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallIpsRules` to retrieve the list of all IPS Control policy rules.
  - Added `GET /firewallIpsRules/{ruleId}` to retrieve the IPS Control policy rule information based on the specified ID.
  - Added `POST /firewallIpsRules` to add a IPS Control policy rule.
  - Added `PUT /firewallIpsRules/{ruleId}` to update the IPS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallIpsRules/{ruleId}` to delete the IPS Control policy rule based on the specified ID.

ZIA File Type Control Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /fileTypeRules` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/lite` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/{ruleId}` to retrieve the File Type Control policy rule information based on the specified ID.
  - Added `POST /fileTypeRules` to add a File Type Control policy rule.
  - Added `PUT /fileTypeRules/{ruleId}` to update the File Type Control policy rule configuration for the specified ID.
  - Added `DELETE /fileTypeRules/{ruleId}` to delete the File Type Control policy rule based on the specified ID.

ZIA Forwarding Control Policy - Proxy Gateways
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /proxyGateways` to retrieve the proxy gateway information.
  - Added `GET /proxyGateways/lite` to retrieve the name and ID of the proxy.

ZIA Cloud Nanolog Streaming Service (NSS)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /nssFeeds` to retrieve the cloud NSS feeds.
  - Added `GET /nssFeeds/{feedId}` to retrieve information about cloud NSS feed based on the specified ID.
  - Added `POST /nssFeeds` to add a new cloud NSS feed.
  - Added `PUT /nssFeeds/{feedId}` to update cloud NSS feed configuration based on the specified ID.
  - Added `DELETE /nssFeeds/{feedId}` to delete cloud NSS feed configuration based on the specified ID.
  - Added `GET /nssFeeds/feedOutputDefaults` to retrieve the default cloud NSS feed output format for different log types.
  - Added `GET /nssFeeds/testConnectivity/{feedId}` to test the connectivity of cloud NSS feed based on the specified ID
  - Added `POST /nssFeeds/validateFeedFormat` to validates the cloud NSS feed format and returns the validation result

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/advancedThreatSettings` to retrieve the advanced threat configuration settings.
  - Added `PUT /cyberThreatProtection/advancedThreatSettings` to update the advanced threat configuration settings.
  - Added `GET /cyberThreatProtection/maliciousUrls` to retrieve the malicious URLs added to the denylist in the Advanced Threat Protection (ATP) policy
  - Added `PUT /cyberThreatProtection/maliciousUrls` to updates the malicious URLs added to the denylist in ATP policy
  - Added `GET /cyberThreatProtection/securityExceptions` to retrieves information about the security exceptions configured for the ATP policy
  - Added `PUT /cyberThreatProtection/securityExceptions` to update security exceptions for the ATP policy

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/atpMalwareInspection` to retrieve the traffic inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareInspection` to update the traffic inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/atpMalwareProtocols` to retrieve the protocol inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareProtocols` to update the protocol inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/malwareSettings` to retrieve the malware protection policy configuration details
  - Added `PUT /cyberThreatProtection/malwareSettings` to update the malware protection policy configuration details.
  - Added `GET /cyberThreatProtection/malwarePolicy` to retrieve information about the security exceptions configured for the Malware Protection policy
  - Added `PUT /cyberThreatProtection/malwarePolicy` to update security exceptions for the Malware Protection policy.

ZIA URL & Cloud App Control Policy Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedUrlFilterAndCloudAppSettings` to retrieve information about URL and Cloud App Control advanced policy settings
  - Added `PUT /advancedUrlFilterAndCloudAppSettings` to update the URL and Cloud App Control advanced policy settings

ZIA Authentication Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /authSettings` to retrieve the organization's default authentication settings information, including authentication profile and Kerberos authentication information.
  - Added `GET /authSettings/lite` to retrieve organization's default authentication settings information.
  - Added `PUT /authSettings` to update the organization's default authentication settings information.

ZIA Advanced Settings
^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedSettings` to retrieve information about the advanced settings.
  - Added `PUT /advancedSettings` to update the advanced settings configuration.

ZIA Cloud Applications
^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cloudApplications/policy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the DLP rules, Cloud App Control rules, Advanced Settings, Bandwidth Classes, and File Type Control rules.
  - Added `GET /cloudApplications/sslPolicy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the SSL Inspection rules.

ZIA Shadow IT Report
^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
- Added `PUT /cloudApplications/bulkUpdate` To Update application status and tag information for predefined or custom cloud applications based on the IDs specified
- Added `GET /cloudApplications/lite` Gets the list of predefined and custom cloud applications
- Added `GET /customTags` Gets the list of custom tags available to assign to cloud applications
- Added `POST /shadowIT/applications/export` Export the Shadow IT Report (in CSV format) for the cloud applications recognized by Zscaler based on their usage in your organization.
- Added `POST /shadowIT/applications/{entity}/exportCsv` Export the Shadow IT Report (in CSV format) for the list of users or known locations identified with using the cloud applications specified in the request.

ZIA Remote Assistance Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /remoteAssistance` to retrieve information about the Remote Assistance option.
  - Added `PUT /remoteAssistance` to update information about the Remote Assistance option. Using this option, you can allow Zscaler Support to access your organization's ZIA Admin Portal for a specified time period to troubleshoot issues.

ZIA Organization Details
^^^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /orgInformation` to retrieve detailed organization information, including headquarter location, geolocation, address, and contact details.
  - Added `GET /orgInformation/lite` to retrieve minimal organization information.
  - Added `GET /subscriptions` to retrieve information about the list of subscriptions enabled for your tenant. Subscriptions define the various features and levels of functionality that are available to your organization.

ZIA End User Notification
^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /eun` to retrieve information browser-based end user notification (EUN) configuration details.
  - Added `PUT /eun` to update the browser-based end user notification (EUN) configuration details.

ZIA Admin Audit Logs
^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /auditlogEntryReport` to retrieve the status of a request for an audit log report.
  - Added `POST /auditlogEntryReport` to create an audit log report for the specified time period and saves it as a CSV file.
  - Added `DELETE /auditlogEntryReport` to cancel the request to create an audit log report.
  - Added `GET /auditlogEntryReport/download` to download the most recently created audit log report.

ZIA Extranets
^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /extranet` to retrieve the list of extranets configured for the organization
  - Added `GET /extranet/lite` Retrieves the name-ID pairs of all extranets configured for an organization
  - Added `GET /extranet/{Id}` Retrieves information about an extranet based on the specified ID.
  - Added `POST /extranet` Adds a new extranet for the organization.
  - Added `PUT /extranet/{Id}` Updates an extranet based on the specified ID
  - Added `DELETE /extranet/{Id}` Deletes an extranet based on the specified ID

ZIA IOT Endpoint
^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA IOT API Endpoints:
  - Added `GET /iotDiscovery/deviceTypes` Retrieve the mapping between device type universally unique identifier (UUID) values and the device type names for all the device types supported by the Zscaler AI/ML.
  - Added `GET /iotDiscovery/categories` Retrieve the mapping between the device category universally unique identifier (UUID) values and the category names for all the device categories supported by the Zscaler AI/ML. The parent of device category is device type.
  - Added `GET /iotDiscovery/classifications` Retrieve the mapping between the device classification universally unique identifier (UUID) values and the classification names for all the device classifications supported by Zscaler AI/ML. The parent of device classification is device category.
  - Added `GET /iotDiscovery/deviceList` Retrieve a list of discovered devices with the following key contexts, IP address, location, ML auto-label, classification, category, and type.

ZIA 3rd-Party App Governance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /apps/app` to search the 3rd-Party App Governance App Catalog by either app ID or URL.
  - Added `POST /apps/app` to submis an app for analysis in the 3rd-Party App Governance Sandbox.
  - Added `GET /apps/search` to search for an app by name. Any app whose name contains the search term (appName) is returned.
  - Added `GET /app_views/list` to retrieve the list of custom views that you have configured in the 3rd-Party App Governance.
  - Added `GET /app_views/{appViewId}/apps` to retrieves all assets (i.e., apps) that are related to a specified argument (i.e., custom view).

ZIA Admin Role Endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /adminRoles/{roleId}` Retrieves the admin role based on the specified ID
    - Added `GET /adminRoles/lite` Retrieves a name and ID dictionary of all admin roles. The list only includes the name and ID for all admin roles.
    - Added `POST /adminRoles` Adds an admin role.
    - Added `PUT /adminRoles/{roleId}` Updates the admin role based on the specified ID.
    - Added `DELETE /adminRoles/{roleId}` Deletes the admin role based on the specified ID.

ZPA Credential Pool (New)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added new ZPA endpoint:
  - Added `GET /credential-pool` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}/credential` Given Privileged credential pool id gets mapped privileged credential info
  - Added `POST /credential-pool` Adds a new privileged credential pool for the specified customer.
  - Added `PUT /credential-pool/{id}` Updates the existing credential pool for the specified customer.
  - Added `DELETE /credential-pool/{id}` Updates the existing credential pool for the specified customer.

ZWA - Zscaler Workflow Automation (NEW)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added new ZWA endpoint:
  - Added `GET /dlp/v1/incidents/transactions/{transactionId}` Gets the list of all DLP incidents associated with the transaction ID
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}` Gets the DLP incident details based on the incident ID.
  - Added `DELETE /dlp/v1/incidents/{dlpIncidentId}` Deletes the DLP incident for the specified incident ID.
  - Added `GET /dlp/v1/incidents{dlpIncidentId}/change-history` Gets the details of updates made to an incident based on the given ID and timeline.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/tickets` Gets the information of the ticket generated for the incident. For example, ticket type, ticket ID, ticket status, etc.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/incident-groups/search` Filters a list of DLP incident groups to which the specified incident ID belongs.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/close` Updates the status of the incident to resolved and closes the incident with a resolution label and a resolution code.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/notes` Adds notes to the incident during updates or status changes.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/labels` Assign lables (a label name and it's associated value) to DLP incidents.
  - Added `POST /dlp/v1/incidents/search` Filters DLP incidents based on the given time range and the field values.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/triggers` Downloads the actual data that triggered the incident.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/evidence` Gets the evidence URL of the incident.

Cloud & Branch Connector - OneAPI Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Cloud & Branch Connector package is now compatible with OneAPI and Legacy API framework. Please refer to README for details.
(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Cloud & Branch Connector package has been renamed from `zcon` to `ztw`

ZTW Policy Management
^^^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ecRules/ecRdr` Retrieves the list of traffic forwarding rules.
    - Added `PUT /ecRules/ecRdr/{ruleId}` Updates a traffic forwarding rule configuration based on the specified ID.
    - Added `POST /ecRules/ecRdr` Creates a new traffic forwarding rule.
    - Added `GET /ecRules/ecRdr/count` Retrieves the count of traffic forwarding rules available in the Cloud & Branch Connector Admin Portal.

ZTW Policy Resources
^^^^^^^^^^^^^^^^^^^^^

(`#258 <https://github.com/zscaler/zscaler-sdk-python/pull/258>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ipSourceGroups` Retrieves the list of source IP groups.
    - Added `GET /ipSourceGroups/lite` Retrieves the list of source IP groups. This request retrieves basic information about the source IP groups, such as name and ID. For extensive details, use the GET /ipSourceGroups request.
    - Added `POST /ipSourceGroups` Adds a new custom source IP group.
    - Added `DELETE /ipSourceGroups/{ipGroupId}` Deletes a source IP group based on the specified ID.
    - Added `GET /ipDestinationGroups` Retrieves the list of destination IP groups.
    - Added `GET /ipDestinationGroups/lite` Retrieves the list of destination IP groups. This request retrieves basic information about the destination IP groups, ID, name, and type. For extensive details, use the GET /ipDestinationGroups request.
    - Added `POST /ipDestinationGroups` Adds a new custom destination IP group.
    - Added `DELETE /ipDestinationGroups/{ipGroupId}` Deletes the destination IP group based on the specified ID. Default destination groups that are automatically created cannot be deleted.
    - Added `GET /ipGroups` Retrieves the list of IP pools.
    - Added `GET /ipGroups/lite` Retrieves the list of IP pools. This request retrieves basic information about the IP pools, such as name and ID. For extensive details, use the GET /ipGroups request.
    - Added `POST /ipGroups` Adds a new custom IP pool.
    - Added `DELETE /ipGroups/{ipGroupId}` Deletes an IP pool based on the specified ID.
    - Added `GET /networkServices` Retrieves the list of all network services. The search parameters find matching values within the name or description attributes.
    - Added `POST /networkServices` Creates a new network service.
    - Added `PUT /networkServices/{serviceId}` Updates the network service information for the specified service ID.
    - Added `DELETE /networkServices/{serviceId}` Deletes the network service for the specified ID.
    - Added `GET /networkServicesGroups` Retrieves the list of network service groups.
    - Added `GET /zpaResources/applicationSegments` Retrieves the list of ZPA application segments that can be configured in traffic forwarding rule criteria.

1.0.1 (April, 22 2025) - BREAKING CHANGES
-----------------------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**


Zscaler OneAPI Support
-----------------------

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_): Added support for (`OneAPI <https://help.zscaler.com/zidentity/what-zidentity>`_) Oauth2 authentication support through (`Zidentity <https://help.zscaler.com/zidentity/what-zidentity>`_)

**NOTES**
  - Starting at v1.0.0 version this SDK provides dual API client functionality and is backwards compatible with the legacy Zscaler API framework.
  - The new OneAPI framework is compatible only with the following products `ZCC/ZIA/ZPA`.
  - The following products `ZTW` - Cloud Connector and `ZDX` and Zscaler Digital Experience, authentication methods remain unnaffected.
  - The package `ZCON` (Zscaler Cloud and Branch Connector) has been renamed to `ZTW`
  - The following products `ZWA` - Zscaler Workflow Automation authentication methods remain unnaffected.

Refer to the (`README <hhttps://github.com/zscaler/zscaler-sdk-python/blob/master/README.md>`_) page for details on client instantiation, and authentication requirements on each individual product.

**WARNING**: Attention Government customers. OneAPI and Zidentity is not currently supported for the following ZIA clouds: `zscalergov` and `zscalerten` or ZPA `GOV`, and `GOVUS`. 
See the Zscaler Legacy API Framework section in the (`README Docs <https://zscaler-sdk-python.readthedocs.io/en/latest/index.html>`_) for more information on how authenticate to these environments using the built-in Legacy API method.

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_): All API clients now support Config Setter object `ZCC/ZTW/ZDX/ZIA/ZPA/ZWA`

ZCC New Endpoints
^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZCC API Endpoints:
  - Added `GET /downloadServiceStatus` to download service status for all devices.
  - Added `GET /getDeviceCleanupInfo` to retrieve device cleanup information.
  - Added `PUT /setDeviceCleanupInfo` to cleanup device information.
  - Added `GET /getDeviceDetails` to retrieve device detailed information.
  - Added `GET /getAdminUsers` to retrieve mobile portal admin user.
  - Added `PUT /editAdminUser` to update mobile portal admin user.
  - Added `GET /getAdminUsersSyncInfo` to retrieve mobile portal admin user sync information.
  - Added `POST /syncZiaZdxAdminUsers` to retrieve mobile portal admin users ZIA and ZDX sync information.
  - Added `POST /syncZpaAdminUsers` to retrieve mobile portal admin users ZPA sync information.
  - Added `GET /getAdminRoles` to retrieve mobile portal admin roles.
  - Added `GET /getCompanyInfo` to retrieve company information.
  - Added `GET /getZdxGroupEntitlements` to retrieve ZDX Group entitlement enablement.
  - Added `PUT /updateZdxGroupEntitlement` to retrieve ZDX Group entitlement enablement.
  - Added `GET /updateZpaGroupEntitlement` to retrieve ZPA Group entitlement enablement.
  - Added `GET /web/policy/listByCompany` to retrieve Web Policy By Company ID.
  - Added `PUT /web/policy/activate` to activate mobile portal web policy
  - Added `PUT /web/policy/edit` to update mobile portal web policy
  - Added `DELETE /web/policy/{policyId}/delete` to delete mobile portal web policy.
  - Added `GET /webAppService/listByCompany` to retrieve Web App Service information By Company ID.
  - Added `GET /webFailOpenPolicy/listByCompany` to retrieve web Fail Open Policy information By Company ID.
  - Added `PUT /webFailOpenPolicy/edit` to update mobile portal web Fail Open Policy.
  - Added `GET /webForwardingProfile/listByCompany` to retrieve Web Forwarding Profile information By Company ID.
  - Added `POST /webForwardingProfile/edit` to create a Web Forwarding Profile.
  - Added `DELETE /webForwardingProfile/{profileId}/delete` to delete Web Forwarding Profile.
  - Added `GET /webTrustedNetwork/listByCompany` to retrieve multiple Web Trusted Network information By Company ID.
  - Added `POST /webTrustedNetwork/edit` to create Web Trusted Network resource.
  - Added `PUT /webTrustedNetwork/edit` to update Web Trusted Network resource.
  - Added `DELETE /webTrustedNetwork/{networkId}/delete` to delete Web Trusted Network resource.
  - Added `GET /getWebPrivacyInfo` to retrieve Web Privacy Info.
  - Added `GET /setWebPrivacyInfo` to update Web Privacy Info.

ZIA Sandbox Submission - BREAKING CHANGES
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Authentication to Zscaler Sandbox now use the following attributes during client instantiation.
 - `sandboxToken` - Can also be sourced from the `ZSCALER_SANDBOX_TOKEN` environment variable.
 - `sandboxCloud` - Can also be sourced from the `ZSCALER_SANDBOX_CLOUD` environment variable.

**NOTE** The previous `ZIA_SANDBOX_TOKEN` has been deprecated.

ZIA Sandbox Rules
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /sandboxRules` to retrieve the list of all Sandbox policy rules.
  - Added `GET /sandboxRules/{ruleId}` to retrieve the Sandbox policy rule information based on the specified ID.
  - Added `POST /sandboxRules` to add a Sandbox policy rule.
  - Added `PUT /sandboxRules/{ruleId}` to update the Sandbox policy rule configuration for the specified ID.
  - Added `DELETE /sandboxRules/{ruleId}` to delete the Sandbox policy rule based on the specified ID.

ZIA DNS Control Rules
^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallDnsRules` to retrieve the list of all DNS Control policy rules.
  - Added `GET /firewallDnsRules/{ruleId}` to retrieve the DNS Control policy rule information based on the specified ID.
  - Added `POST /firewallDnsRules` to add a DNS Control policy rules.
  - Added `PUT /firewallDnsRules/{ruleId}` to update the DNS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallDnsRules/{ruleId}` to delete the DNS Control policy rule based on the specified ID.

ZIA IPS Control Rules
^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallIpsRules` to retrieve the list of all IPS Control policy rules.
  - Added `GET /firewallIpsRules/{ruleId}` to retrieve the IPS Control policy rule information based on the specified ID.
  - Added `POST /firewallIpsRules` to add a IPS Control policy rule.
  - Added `PUT /firewallIpsRules/{ruleId}` to update the IPS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallIpsRules/{ruleId}` to delete the IPS Control policy rule based on the specified ID.

ZIA File Type Control Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /fileTypeRules` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/lite` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/{ruleId}` to retrieve the File Type Control policy rule information based on the specified ID.
  - Added `POST /fileTypeRules` to add a File Type Control policy rule.
  - Added `PUT /fileTypeRules/{ruleId}` to update the File Type Control policy rule configuration for the specified ID.
  - Added `DELETE /fileTypeRules/{ruleId}` to delete the File Type Control policy rule based on the specified ID.

ZIA Forwarding Control Policy - Proxy Gateways
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /proxyGateways` to retrieve the proxy gateway information.
  - Added `GET /proxyGateways/lite` to retrieve the name and ID of the proxy.

ZIA Cloud Nanolog Streaming Service (NSS)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /nssFeeds` to retrieve the cloud NSS feeds.
  - Added `GET /nssFeeds/{feedId}` to retrieve information about cloud NSS feed based on the specified ID.
  - Added `POST /nssFeeds` to add a new cloud NSS feed.
  - Added `PUT /nssFeeds/{feedId}` to update cloud NSS feed configuration based on the specified ID.
  - Added `DELETE /nssFeeds/{feedId}` to delete cloud NSS feed configuration based on the specified ID.
  - Added `GET /nssFeeds/feedOutputDefaults` to retrieve the default cloud NSS feed output format for different log types.
  - Added `GET /nssFeeds/testConnectivity/{feedId}` to test the connectivity of cloud NSS feed based on the specified ID
  - Added `POST /nssFeeds/validateFeedFormat` to validates the cloud NSS feed format and returns the validation result

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/advancedThreatSettings` to retrieve the advanced threat configuration settings.
  - Added `PUT /cyberThreatProtection/advancedThreatSettings` to update the advanced threat configuration settings.
  - Added `GET /cyberThreatProtection/maliciousUrls` to retrieve the malicious URLs added to the denylist in the Advanced Threat Protection (ATP) policy
  - Added `PUT /cyberThreatProtection/maliciousUrls` to updates the malicious URLs added to the denylist in ATP policy
  - Added `GET /cyberThreatProtection/securityExceptions` to retrieves information about the security exceptions configured for the ATP policy
  - Added `PUT /cyberThreatProtection/securityExceptions` to update security exceptions for the ATP policy

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/atpMalwareInspection` to retrieve the traffic inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareInspection` to update the traffic inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/atpMalwareProtocols` to retrieve the protocol inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareProtocols` to update the protocol inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/malwareSettings` to retrieve the malware protection policy configuration details
  - Added `PUT /cyberThreatProtection/malwareSettings` to update the malware protection policy configuration details.
  - Added `GET /cyberThreatProtection/malwarePolicy` to retrieve information about the security exceptions configured for the Malware Protection policy
  - Added `PUT /cyberThreatProtection/malwarePolicy` to update security exceptions for the Malware Protection policy.

ZIA URL & Cloud App Control Policy Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedUrlFilterAndCloudAppSettings` to retrieve information about URL and Cloud App Control advanced policy settings
  - Added `PUT /advancedUrlFilterAndCloudAppSettings` to update the URL and Cloud App Control advanced policy settings

ZIA Authentication Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /authSettings` to retrieve the organization's default authentication settings information, including authentication profile and Kerberos authentication information.
  - Added `GET /authSettings/lite` to retrieve organization's default authentication settings information.
  - Added `PUT /authSettings` to update the organization's default authentication settings information.

ZIA Advanced Settings
^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedSettings` to retrieve information about the advanced settings.
  - Added `PUT /advancedSettings` to update the advanced settings configuration.

ZIA Cloud Applications
^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cloudApplications/policy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the DLP rules, Cloud App Control rules, Advanced Settings, Bandwidth Classes, and File Type Control rules.
  - Added `GET /cloudApplications/sslPolicy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the SSL Inspection rules.

ZIA Shadow IT Report
^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
- Added `PUT /cloudApplications/bulkUpdate` To Update application status and tag information for predefined or custom cloud applications based on the IDs specified
- Added `GET /cloudApplications/lite` Gets the list of predefined and custom cloud applications
- Added `GET /customTags` Gets the list of custom tags available to assign to cloud applications
- Added `POST /shadowIT/applications/export` Export the Shadow IT Report (in CSV format) for the cloud applications recognized by Zscaler based on their usage in your organization.
- Added `POST /shadowIT/applications/{entity}/exportCsv` Export the Shadow IT Report (in CSV format) for the list of users or known locations identified with using the cloud applications specified in the request.

ZIA Remote Assistance Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /remoteAssistance` to retrieve information about the Remote Assistance option.
  - Added `PUT /remoteAssistance` to update information about the Remote Assistance option. Using this option, you can allow Zscaler Support to access your organization's ZIA Admin Portal for a specified time period to troubleshoot issues.

ZIA Organization Details
^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /orgInformation` to retrieve detailed organization information, including headquarter location, geolocation, address, and contact details.
  - Added `GET /orgInformation/lite` to retrieve minimal organization information.
  - Added `GET /subscriptions` to retrieve information about the list of subscriptions enabled for your tenant. Subscriptions define the various features and levels of functionality that are available to your organization.

ZIA End User Notification
^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /eun` to retrieve information browser-based end user notification (EUN) configuration details.
  - Added `PUT /eun` to update the browser-based end user notification (EUN) configuration details.

ZIA Admin Audit Logs
^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /auditlogEntryReport` to retrieve the status of a request for an audit log report.
  - Added `POST /auditlogEntryReport` to create an audit log report for the specified time period and saves it as a CSV file.
  - Added `DELETE /auditlogEntryReport` to cancel the request to create an audit log report.
  - Added `GET /auditlogEntryReport/download` to download the most recently created audit log report.

ZIA Extranets
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /extranet` to retrieve the list of extranets configured for the organization
  - Added `GET /extranet/lite` Retrieves the name-ID pairs of all extranets configured for an organization
  - Added `GET /extranet/{Id}` Retrieves information about an extranet based on the specified ID.
  - Added `POST /extranet` Adds a new extranet for the organization.
  - Added `PUT /extranet/{Id}` Updates an extranet based on the specified ID
  - Added `DELETE /extranet/{Id}` Deletes an extranet based on the specified ID

ZIA IOT Endpoint
^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA IOT API Endpoints:
  - Added `GET /iotDiscovery/deviceTypes` Retrieve the mapping between device type universally unique identifier (UUID) values and the device type names for all the device types supported by the Zscaler AI/ML.
  - Added `GET /iotDiscovery/categories` Retrieve the mapping between the device category universally unique identifier (UUID) values and the category names for all the device categories supported by the Zscaler AI/ML. The parent of device category is device type.
  - Added `GET /iotDiscovery/classifications` Retrieve the mapping between the device classification universally unique identifier (UUID) values and the classification names for all the device classifications supported by Zscaler AI/ML. The parent of device classification is device category.
  - Added `GET /iotDiscovery/deviceList` Retrieve a list of discovered devices with the following key contexts, IP address, location, ML auto-label, classification, category, and type.

ZIA 3rd-Party App Governance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /apps/app` to search the 3rd-Party App Governance App Catalog by either app ID or URL.
  - Added `POST /apps/app` to submis an app for analysis in the 3rd-Party App Governance Sandbox.
  - Added `GET /apps/search` to search for an app by name. Any app whose name contains the search term (appName) is returned.
  - Added `GET /app_views/list` to retrieve the list of custom views that you have configured in the 3rd-Party App Governance.
  - Added `GET /app_views/{appViewId}/apps` to retrieves all assets (i.e., apps) that are related to a specified argument (i.e., custom view).

ZIA Admin Role Endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /adminRoles/{roleId}` Retrieves the admin role based on the specified ID
    - Added `GET /adminRoles/lite` Retrieves a name and ID dictionary of all admin roles. The list only includes the name and ID for all admin roles.
    - Added `POST /adminRoles` Adds an admin role.
    - Added `PUT /adminRoles/{roleId}` Updates the admin role based on the specified ID.
    - Added `DELETE /adminRoles/{roleId}` Deletes the admin role based on the specified ID.

ZPA Credential Pool (New)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added new ZPA endpoint:
  - Added `GET /credential-pool` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}/credential` Given Privileged credential pool id gets mapped privileged credential info
  - Added `POST /credential-pool` Adds a new privileged credential pool for the specified customer.
  - Added `PUT /credential-pool/{id}` Updates the existing credential pool for the specified customer.
  - Added `DELETE /credential-pool/{id}` Updates the existing credential pool for the specified customer.

ZWA - Zscaler Workflow Automation (NEW)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added new ZWA endpoint:
  - Added `GET /dlp/v1/incidents/transactions/{transactionId}` Gets the list of all DLP incidents associated with the transaction ID
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}` Gets the DLP incident details based on the incident ID.
  - Added `DELETE /dlp/v1/incidents/{dlpIncidentId}` Deletes the DLP incident for the specified incident ID.
  - Added `GET /dlp/v1/incidents{dlpIncidentId}/change-history` Gets the details of updates made to an incident based on the given ID and timeline.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/tickets` Gets the information of the ticket generated for the incident. For example, ticket type, ticket ID, ticket status, etc.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/incident-groups/search` Filters a list of DLP incident groups to which the specified incident ID belongs.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/close` Updates the status of the incident to resolved and closes the incident with a resolution label and a resolution code.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/notes` Adds notes to the incident during updates or status changes.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/labels` Assign lables (a label name and it's associated value) to DLP incidents.
  - Added `POST /dlp/v1/incidents/search` Filters DLP incidents based on the given time range and the field values.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/triggers` Downloads the actual data that triggered the incident.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/evidence` Gets the evidence URL of the incident.

Cloud & Branch Connector - OneAPI Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Cloud & Branch Connector package is now compatible with OneAPI and Legacy API framework. Please refer to README for details.
(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Cloud & Branch Connector package has been renamed from `zcon` to `ztw`

ZTW Policy Management
^^^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ecRules/ecRdr` Retrieves the list of traffic forwarding rules.
    - Added `PUT /ecRules/ecRdr/{ruleId}` Updates a traffic forwarding rule configuration based on the specified ID.
    - Added `POST /ecRules/ecRdr` Creates a new traffic forwarding rule.
    - Added `GET /ecRules/ecRdr/count` Retrieves the count of traffic forwarding rules available in the Cloud & Branch Connector Admin Portal.

ZTW Policy Resources
^^^^^^^^^^^^^^^^^^^^^

(`#257 <https://github.com/zscaler/zscaler-sdk-python/pull/257>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ipSourceGroups` Retrieves the list of source IP groups.
    - Added `GET /ipSourceGroups/lite` Retrieves the list of source IP groups. This request retrieves basic information about the source IP groups, such as name and ID. For extensive details, use the GET /ipSourceGroups request.
    - Added `POST /ipSourceGroups` Adds a new custom source IP group.
    - Added `DELETE /ipSourceGroups/{ipGroupId}` Deletes a source IP group based on the specified ID.
    - Added `GET /ipDestinationGroups` Retrieves the list of destination IP groups.
    - Added `GET /ipDestinationGroups/lite` Retrieves the list of destination IP groups. This request retrieves basic information about the destination IP groups, ID, name, and type. For extensive details, use the GET /ipDestinationGroups request.
    - Added `POST /ipDestinationGroups` Adds a new custom destination IP group.
    - Added `DELETE /ipDestinationGroups/{ipGroupId}` Deletes the destination IP group based on the specified ID. Default destination groups that are automatically created cannot be deleted.
    - Added `GET /ipGroups` Retrieves the list of IP pools.
    - Added `GET /ipGroups/lite` Retrieves the list of IP pools. This request retrieves basic information about the IP pools, such as name and ID. For extensive details, use the GET /ipGroups request.
    - Added `POST /ipGroups` Adds a new custom IP pool.
    - Added `DELETE /ipGroups/{ipGroupId}` Deletes an IP pool based on the specified ID.
    - Added `GET /networkServices` Retrieves the list of all network services. The search parameters find matching values within the name or description attributes.
    - Added `POST /networkServices` Creates a new network service.
    - Added `PUT /networkServices/{serviceId}` Updates the network service information for the specified service ID.
    - Added `DELETE /networkServices/{serviceId}` Deletes the network service for the specified ID.
    - Added `GET /networkServicesGroups` Retrieves the list of network service groups.
    - Added `GET /zpaResources/applicationSegments` Retrieves the list of ZPA application segments that can be configured in traffic forwarding rule criteria.

1.0.1 (April, 22 2025) - BREAKING CHANGES
-----------------------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**


Zscaler OneAPI Support
-----------------------

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_): Added support for (`OneAPI <https://help.zscaler.com/zidentity/what-zidentity>`_) Oauth2 authentication support through (`Zidentity <https://help.zscaler.com/zidentity/what-zidentity>`_)

**NOTES**
  - Starting at v1.0.0 version this SDK provides dual API client functionality and is backwards compatible with the legacy Zscaler API framework.
  - The new OneAPI framework is compatible only with the following products `ZCC/ZIA/ZPA`.
  - The following products `ZTW` - Cloud Connector and `ZDX` and Zscaler Digital Experience, authentication methods remain unnaffected.
  - The package `ZCON` (Zscaler Cloud and Branch Connector) has been renamed to `ZTW`
  - The following products `ZWA` - Zscaler Workflow Automation authentication methods remain unnaffected.

Refer to the (`README <hhttps://github.com/zscaler/zscaler-sdk-python/blob/master/README.md>`_) page for details on client instantiation, and authentication requirements on each individual product.

**WARNING**: Attention Government customers. OneAPI and Zidentity is not currently supported for the following ZIA clouds: `zscalergov` and `zscalerten` or ZPA `GOV`, and `GOVUS`. 
See the Zscaler Legacy API Framework section in the (`README Docs <https://zscaler-sdk-python.readthedocs.io/en/latest/index.html>`_) for more information on how authenticate to these environments using the built-in Legacy API method.

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_): All API clients now support Config Setter object `ZCC/ZTW/ZDX/ZIA/ZPA/ZWA`

ZCC New Endpoints
^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZCC API Endpoints:
  - Added `GET /downloadServiceStatus` to download service status for all devices.
  - Added `GET /getDeviceCleanupInfo` to retrieve device cleanup information.
  - Added `PUT /setDeviceCleanupInfo` to cleanup device information.
  - Added `GET /getDeviceDetails` to retrieve device detailed information.
  - Added `GET /getAdminUsers` to retrieve mobile portal admin user.
  - Added `PUT /editAdminUser` to update mobile portal admin user.
  - Added `GET /getAdminUsersSyncInfo` to retrieve mobile portal admin user sync information.
  - Added `POST /syncZiaZdxAdminUsers` to retrieve mobile portal admin users ZIA and ZDX sync information.
  - Added `POST /syncZpaAdminUsers` to retrieve mobile portal admin users ZPA sync information.
  - Added `GET /getAdminRoles` to retrieve mobile portal admin roles.
  - Added `GET /getCompanyInfo` to retrieve company information.
  - Added `GET /getZdxGroupEntitlements` to retrieve ZDX Group entitlement enablement.
  - Added `PUT /updateZdxGroupEntitlement` to retrieve ZDX Group entitlement enablement.
  - Added `GET /updateZpaGroupEntitlement` to retrieve ZPA Group entitlement enablement.
  - Added `GET /web/policy/listByCompany` to retrieve Web Policy By Company ID.
  - Added `PUT /web/policy/activate` to activate mobile portal web policy
  - Added `PUT /web/policy/edit` to update mobile portal web policy
  - Added `DELETE /web/policy/{policyId}/delete` to delete mobile portal web policy.
  - Added `GET /webAppService/listByCompany` to retrieve Web App Service information By Company ID.
  - Added `GET /webFailOpenPolicy/listByCompany` to retrieve web Fail Open Policy information By Company ID.
  - Added `PUT /webFailOpenPolicy/edit` to update mobile portal web Fail Open Policy.
  - Added `GET /webForwardingProfile/listByCompany` to retrieve Web Forwarding Profile information By Company ID.
  - Added `POST /webForwardingProfile/edit` to create a Web Forwarding Profile.
  - Added `DELETE /webForwardingProfile/{profileId}/delete` to delete Web Forwarding Profile.
  - Added `GET /webTrustedNetwork/listByCompany` to retrieve multiple Web Trusted Network information By Company ID.
  - Added `POST /webTrustedNetwork/edit` to create Web Trusted Network resource.
  - Added `PUT /webTrustedNetwork/edit` to update Web Trusted Network resource.
  - Added `DELETE /webTrustedNetwork/{networkId}/delete` to delete Web Trusted Network resource.
  - Added `GET /getWebPrivacyInfo` to retrieve Web Privacy Info.
  - Added `GET /setWebPrivacyInfo` to update Web Privacy Info.

ZIA Sandbox Submission - BREAKING CHANGES
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Authentication to Zscaler Sandbox now use the following attributes during client instantiation.
 - `sandboxToken` - Can also be sourced from the `ZSCALER_SANDBOX_TOKEN` environment variable.
 - `sandboxCloud` - Can also be sourced from the `ZSCALER_SANDBOX_CLOUD` environment variable.

**NOTE** The previous `ZIA_SANDBOX_TOKEN` has been deprecated.

ZIA Sandbox Rules
^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /sandboxRules` to retrieve the list of all Sandbox policy rules.
  - Added `GET /sandboxRules/{ruleId}` to retrieve the Sandbox policy rule information based on the specified ID.
  - Added `POST /sandboxRules` to add a Sandbox policy rule.
  - Added `PUT /sandboxRules/{ruleId}` to update the Sandbox policy rule configuration for the specified ID.
  - Added `DELETE /sandboxRules/{ruleId}` to delete the Sandbox policy rule based on the specified ID.

ZIA DNS Control Rules
^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallDnsRules` to retrieve the list of all DNS Control policy rules.
  - Added `GET /firewallDnsRules/{ruleId}` to retrieve the DNS Control policy rule information based on the specified ID.
  - Added `POST /firewallDnsRules` to add a DNS Control policy rules.
  - Added `PUT /firewallDnsRules/{ruleId}` to update the DNS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallDnsRules/{ruleId}` to delete the DNS Control policy rule based on the specified ID.

ZIA IPS Control Rules
^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallIpsRules` to retrieve the list of all IPS Control policy rules.
  - Added `GET /firewallIpsRules/{ruleId}` to retrieve the IPS Control policy rule information based on the specified ID.
  - Added `POST /firewallIpsRules` to add a IPS Control policy rule.
  - Added `PUT /firewallIpsRules/{ruleId}` to update the IPS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallIpsRules/{ruleId}` to delete the IPS Control policy rule based on the specified ID.

ZIA File Type Control Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /fileTypeRules` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/lite` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/{ruleId}` to retrieve the File Type Control policy rule information based on the specified ID.
  - Added `POST /fileTypeRules` to add a File Type Control policy rule.
  - Added `PUT /fileTypeRules/{ruleId}` to update the File Type Control policy rule configuration for the specified ID.
  - Added `DELETE /fileTypeRules/{ruleId}` to delete the File Type Control policy rule based on the specified ID.

ZIA Forwarding Control Policy - Proxy Gateways
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /proxyGateways` to retrieve the proxy gateway information.
  - Added `GET /proxyGateways/lite` to retrieve the name and ID of the proxy.

ZIA Cloud Nanolog Streaming Service (NSS)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /nssFeeds` to retrieve the cloud NSS feeds.
  - Added `GET /nssFeeds/{feedId}` to retrieve information about cloud NSS feed based on the specified ID.
  - Added `POST /nssFeeds` to add a new cloud NSS feed.
  - Added `PUT /nssFeeds/{feedId}` to update cloud NSS feed configuration based on the specified ID.
  - Added `DELETE /nssFeeds/{feedId}` to delete cloud NSS feed configuration based on the specified ID.
  - Added `GET /nssFeeds/feedOutputDefaults` to retrieve the default cloud NSS feed output format for different log types.
  - Added `GET /nssFeeds/testConnectivity/{feedId}` to test the connectivity of cloud NSS feed based on the specified ID
  - Added `POST /nssFeeds/validateFeedFormat` to validates the cloud NSS feed format and returns the validation result

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/advancedThreatSettings` to retrieve the advanced threat configuration settings.
  - Added `PUT /cyberThreatProtection/advancedThreatSettings` to update the advanced threat configuration settings.
  - Added `GET /cyberThreatProtection/maliciousUrls` to retrieve the malicious URLs added to the denylist in the Advanced Threat Protection (ATP) policy
  - Added `PUT /cyberThreatProtection/maliciousUrls` to updates the malicious URLs added to the denylist in ATP policy
  - Added `GET /cyberThreatProtection/securityExceptions` to retrieves information about the security exceptions configured for the ATP policy
  - Added `PUT /cyberThreatProtection/securityExceptions` to update security exceptions for the ATP policy

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/atpMalwareInspection` to retrieve the traffic inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareInspection` to update the traffic inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/atpMalwareProtocols` to retrieve the protocol inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareProtocols` to update the protocol inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/malwareSettings` to retrieve the malware protection policy configuration details
  - Added `PUT /cyberThreatProtection/malwareSettings` to update the malware protection policy configuration details.
  - Added `GET /cyberThreatProtection/malwarePolicy` to retrieve information about the security exceptions configured for the Malware Protection policy
  - Added `PUT /cyberThreatProtection/malwarePolicy` to update security exceptions for the Malware Protection policy.

ZIA URL & Cloud App Control Policy Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedUrlFilterAndCloudAppSettings` to retrieve information about URL and Cloud App Control advanced policy settings
  - Added `PUT /advancedUrlFilterAndCloudAppSettings` to update the URL and Cloud App Control advanced policy settings

ZIA Authentication Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /authSettings` to retrieve the organization's default authentication settings information, including authentication profile and Kerberos authentication information.
  - Added `GET /authSettings/lite` to retrieve organization's default authentication settings information.
  - Added `PUT /authSettings` to update the organization's default authentication settings information.

ZIA Advanced Settings
^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedSettings` to retrieve information about the advanced settings.
  - Added `PUT /advancedSettings` to update the advanced settings configuration.

ZIA Cloud Applications
^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cloudApplications/policy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the DLP rules, Cloud App Control rules, Advanced Settings, Bandwidth Classes, and File Type Control rules.
  - Added `GET /cloudApplications/sslPolicy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the SSL Inspection rules.

ZIA Shadow IT Report
^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
- Added `PUT /cloudApplications/bulkUpdate` To Update application status and tag information for predefined or custom cloud applications based on the IDs specified
- Added `GET /cloudApplications/lite` Gets the list of predefined and custom cloud applications
- Added `GET /customTags` Gets the list of custom tags available to assign to cloud applications
- Added `POST /shadowIT/applications/export` Export the Shadow IT Report (in CSV format) for the cloud applications recognized by Zscaler based on their usage in your organization.
- Added `POST /shadowIT/applications/{entity}/exportCsv` Export the Shadow IT Report (in CSV format) for the list of users or known locations identified with using the cloud applications specified in the request.

ZIA Remote Assistance Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /remoteAssistance` to retrieve information about the Remote Assistance option.
  - Added `PUT /remoteAssistance` to update information about the Remote Assistance option. Using this option, you can allow Zscaler Support to access your organization's ZIA Admin Portal for a specified time period to troubleshoot issues.

ZIA Organization Details
^^^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /orgInformation` to retrieve detailed organization information, including headquarter location, geolocation, address, and contact details.
  - Added `GET /orgInformation/lite` to retrieve minimal organization information.
  - Added `GET /subscriptions` to retrieve information about the list of subscriptions enabled for your tenant. Subscriptions define the various features and levels of functionality that are available to your organization.

ZIA End User Notification
^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /eun` to retrieve information browser-based end user notification (EUN) configuration details.
  - Added `PUT /eun` to update the browser-based end user notification (EUN) configuration details.

ZIA Admin Audit Logs
^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /auditlogEntryReport` to retrieve the status of a request for an audit log report.
  - Added `POST /auditlogEntryReport` to create an audit log report for the specified time period and saves it as a CSV file.
  - Added `DELETE /auditlogEntryReport` to cancel the request to create an audit log report.
  - Added `GET /auditlogEntryReport/download` to download the most recently created audit log report.

ZIA Extranets
^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /extranet` to retrieve the list of extranets configured for the organization
  - Added `GET /extranet/lite` Retrieves the name-ID pairs of all extranets configured for an organization
  - Added `GET /extranet/{Id}` Retrieves information about an extranet based on the specified ID.
  - Added `POST /extranet` Adds a new extranet for the organization.
  - Added `PUT /extranet/{Id}` Updates an extranet based on the specified ID
  - Added `DELETE /extranet/{Id}` Deletes an extranet based on the specified ID

ZIA IOT Endpoint
^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA IOT API Endpoints:
  - Added `GET /iotDiscovery/deviceTypes` Retrieve the mapping between device type universally unique identifier (UUID) values and the device type names for all the device types supported by the Zscaler AI/ML.
  - Added `GET /iotDiscovery/categories` Retrieve the mapping between the device category universally unique identifier (UUID) values and the category names for all the device categories supported by the Zscaler AI/ML. The parent of device category is device type.
  - Added `GET /iotDiscovery/classifications` Retrieve the mapping between the device classification universally unique identifier (UUID) values and the classification names for all the device classifications supported by Zscaler AI/ML. The parent of device classification is device category.
  - Added `GET /iotDiscovery/deviceList` Retrieve a list of discovered devices with the following key contexts, IP address, location, ML auto-label, classification, category, and type.

ZIA 3rd-Party App Governance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /apps/app` to search the 3rd-Party App Governance App Catalog by either app ID or URL.
  - Added `POST /apps/app` to submis an app for analysis in the 3rd-Party App Governance Sandbox.
  - Added `GET /apps/search` to search for an app by name. Any app whose name contains the search term (appName) is returned.
  - Added `GET /app_views/list` to retrieve the list of custom views that you have configured in the 3rd-Party App Governance.
  - Added `GET /app_views/{appViewId}/apps` to retrieves all assets (i.e., apps) that are related to a specified argument (i.e., custom view).

ZIA Admin Role Endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /adminRoles/{roleId}` Retrieves the admin role based on the specified ID
    - Added `GET /adminRoles/lite` Retrieves a name and ID dictionary of all admin roles. The list only includes the name and ID for all admin roles.
    - Added `POST /adminRoles` Adds an admin role.
    - Added `PUT /adminRoles/{roleId}` Updates the admin role based on the specified ID.
    - Added `DELETE /adminRoles/{roleId}` Deletes the admin role based on the specified ID.

ZPA Credential Pool (New)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added new ZPA endpoint:
  - Added `GET /credential-pool` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}/credential` Given Privileged credential pool id gets mapped privileged credential info
  - Added `POST /credential-pool` Adds a new privileged credential pool for the specified customer.
  - Added `PUT /credential-pool/{id}` Updates the existing credential pool for the specified customer.
  - Added `DELETE /credential-pool/{id}` Updates the existing credential pool for the specified customer.

ZWA - Zscaler Workflow Automation (NEW)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added new ZWA endpoint:
  - Added `GET /dlp/v1/incidents/transactions/{transactionId}` Gets the list of all DLP incidents associated with the transaction ID
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}` Gets the DLP incident details based on the incident ID.
  - Added `DELETE /dlp/v1/incidents/{dlpIncidentId}` Deletes the DLP incident for the specified incident ID.
  - Added `GET /dlp/v1/incidents{dlpIncidentId}/change-history` Gets the details of updates made to an incident based on the given ID and timeline.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/tickets` Gets the information of the ticket generated for the incident. For example, ticket type, ticket ID, ticket status, etc.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/incident-groups/search` Filters a list of DLP incident groups to which the specified incident ID belongs.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/close` Updates the status of the incident to resolved and closes the incident with a resolution label and a resolution code.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/notes` Adds notes to the incident during updates or status changes.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/labels` Assign lables (a label name and it's associated value) to DLP incidents.
  - Added `POST /dlp/v1/incidents/search` Filters DLP incidents based on the given time range and the field values.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/triggers` Downloads the actual data that triggered the incident.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/evidence` Gets the evidence URL of the incident.

Cloud & Branch Connector - OneAPI Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Cloud & Branch Connector package is now compatible with OneAPI and Legacy API framework. Please refer to README for details.
(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Cloud & Branch Connector package has been renamed from `zcon` to `ztw`

ZTW Policy Management
^^^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ecRules/ecRdr` Retrieves the list of traffic forwarding rules.
    - Added `PUT /ecRules/ecRdr/{ruleId}` Updates a traffic forwarding rule configuration based on the specified ID.
    - Added `POST /ecRules/ecRdr` Creates a new traffic forwarding rule.
    - Added `GET /ecRules/ecRdr/count` Retrieves the count of traffic forwarding rules available in the Cloud & Branch Connector Admin Portal.

ZTW Policy Resources
^^^^^^^^^^^^^^^^^^^^^

(`#256 <https://github.com/zscaler/zscaler-sdk-python/pull/256>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ipSourceGroups` Retrieves the list of source IP groups.
    - Added `GET /ipSourceGroups/lite` Retrieves the list of source IP groups. This request retrieves basic information about the source IP groups, such as name and ID. For extensive details, use the GET /ipSourceGroups request.
    - Added `POST /ipSourceGroups` Adds a new custom source IP group.
    - Added `DELETE /ipSourceGroups/{ipGroupId}` Deletes a source IP group based on the specified ID.
    - Added `GET /ipDestinationGroups` Retrieves the list of destination IP groups.
    - Added `GET /ipDestinationGroups/lite` Retrieves the list of destination IP groups. This request retrieves basic information about the destination IP groups, ID, name, and type. For extensive details, use the GET /ipDestinationGroups request.
    - Added `POST /ipDestinationGroups` Adds a new custom destination IP group.
    - Added `DELETE /ipDestinationGroups/{ipGroupId}` Deletes the destination IP group based on the specified ID. Default destination groups that are automatically created cannot be deleted.
    - Added `GET /ipGroups` Retrieves the list of IP pools.
    - Added `GET /ipGroups/lite` Retrieves the list of IP pools. This request retrieves basic information about the IP pools, such as name and ID. For extensive details, use the GET /ipGroups request.
    - Added `POST /ipGroups` Adds a new custom IP pool.
    - Added `DELETE /ipGroups/{ipGroupId}` Deletes an IP pool based on the specified ID.
    - Added `GET /networkServices` Retrieves the list of all network services. The search parameters find matching values within the name or description attributes.
    - Added `POST /networkServices` Creates a new network service.
    - Added `PUT /networkServices/{serviceId}` Updates the network service information for the specified service ID.
    - Added `DELETE /networkServices/{serviceId}` Deletes the network service for the specified ID.
    - Added `GET /networkServicesGroups` Retrieves the list of network service groups.
    - Added `GET /zpaResources/applicationSegments` Retrieves the list of ZPA application segments that can be configured in traffic forwarding rule criteria.

1.0.0 (April, 22 2025) - BREAKING CHANGES
-----------------------------------------

Notes
-----

- Python Versions: **v3.8, v3.9, v3.10, v3.11**


Zscaler OneAPI Support
-----------------------

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_): Added support for (`OneAPI <https://help.zscaler.com/zidentity/what-zidentity>`_) Oauth2 authentication support through (`Zidentity <https://help.zscaler.com/zidentity/what-zidentity>`_)

**NOTES**
  - Starting at v1.0.0 version this SDK provides dual API client functionality and is backwards compatible with the legacy Zscaler API framework.
  - The new OneAPI framework is compatible only with the following products `ZCC/ZIA/ZPA`.
  - The following products `ZTW` - Cloud Connector and `ZDX` and Zscaler Digital Experience, authentication methods remain unnaffected.
  - The package `ZCON` (Zscaler Cloud and Branch Connector) has been renamed to `ZTW`
  - The following products `ZWA` - Zscaler Workflow Automation authentication methods remain unnaffected.

Refer to the (`README <hhttps://github.com/zscaler/zscaler-sdk-python/blob/master/README.md>`_) page for details on client instantiation, and authentication requirements on each individual product.

**WARNING**: Attention Government customers. OneAPI and Zidentity is not currently supported for the following ZIA clouds: `zscalergov` and `zscalerten` or ZPA `GOV`, and `GOVUS`. 
See the Zscaler Legacy API Framework section in the (`README Docs <https://zscaler-sdk-python.readthedocs.io/en/latest/index.html>`_) for more information on how authenticate to these environments using the built-in Legacy API method.

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_): All API clients now support Config Setter object `ZCC/ZTW/ZDX/ZIA/ZPA/ZWA`

ZCC New Endpoints
^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZCC API Endpoints:
  - Added `GET /downloadServiceStatus` to download service status for all devices.
  - Added `GET /getDeviceCleanupInfo` to retrieve device cleanup information.
  - Added `PUT /setDeviceCleanupInfo` to cleanup device information.
  - Added `GET /getDeviceDetails` to retrieve device detailed information.
  - Added `GET /getAdminUsers` to retrieve mobile portal admin user.
  - Added `PUT /editAdminUser` to update mobile portal admin user.
  - Added `GET /getAdminUsersSyncInfo` to retrieve mobile portal admin user sync information.
  - Added `POST /syncZiaZdxAdminUsers` to retrieve mobile portal admin users ZIA and ZDX sync information.
  - Added `POST /syncZpaAdminUsers` to retrieve mobile portal admin users ZPA sync information.
  - Added `GET /getAdminRoles` to retrieve mobile portal admin roles.
  - Added `GET /getCompanyInfo` to retrieve company information.
  - Added `GET /getZdxGroupEntitlements` to retrieve ZDX Group entitlement enablement.
  - Added `PUT /updateZdxGroupEntitlement` to retrieve ZDX Group entitlement enablement.
  - Added `GET /updateZpaGroupEntitlement` to retrieve ZPA Group entitlement enablement.
  - Added `GET /web/policy/listByCompany` to retrieve Web Policy By Company ID.
  - Added `PUT /web/policy/activate` to activate mobile portal web policy
  - Added `PUT /web/policy/edit` to update mobile portal web policy
  - Added `DELETE /web/policy/{policyId}/delete` to delete mobile portal web policy.
  - Added `GET /webAppService/listByCompany` to retrieve Web App Service information By Company ID.
  - Added `GET /webFailOpenPolicy/listByCompany` to retrieve web Fail Open Policy information By Company ID.
  - Added `PUT /webFailOpenPolicy/edit` to update mobile portal web Fail Open Policy.
  - Added `GET /webForwardingProfile/listByCompany` to retrieve Web Forwarding Profile information By Company ID.
  - Added `POST /webForwardingProfile/edit` to create a Web Forwarding Profile.
  - Added `DELETE /webForwardingProfile/{profileId}/delete` to delete Web Forwarding Profile.
  - Added `GET /webTrustedNetwork/listByCompany` to retrieve multiple Web Trusted Network information By Company ID.
  - Added `POST /webTrustedNetwork/edit` to create Web Trusted Network resource.
  - Added `PUT /webTrustedNetwork/edit` to update Web Trusted Network resource.
  - Added `DELETE /webTrustedNetwork/{networkId}/delete` to delete Web Trusted Network resource.
  - Added `GET /getWebPrivacyInfo` to retrieve Web Privacy Info.
  - Added `GET /setWebPrivacyInfo` to update Web Privacy Info.

ZIA Sandbox Submission - BREAKING CHANGES
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Authentication to Zscaler Sandbox now use the following attributes during client instantiation.
 - `sandboxToken` - Can also be sourced from the `ZSCALER_SANDBOX_TOKEN` environment variable.
 - `sandboxCloud` - Can also be sourced from the `ZSCALER_SANDBOX_CLOUD` environment variable.

**NOTE** The previous `ZIA_SANDBOX_TOKEN` has been deprecated.

ZIA Sandbox Rules
^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /sandboxRules` to retrieve the list of all Sandbox policy rules.
  - Added `GET /sandboxRules/{ruleId}` to retrieve the Sandbox policy rule information based on the specified ID.
  - Added `POST /sandboxRules` to add a Sandbox policy rule.
  - Added `PUT /sandboxRules/{ruleId}` to update the Sandbox policy rule configuration for the specified ID.
  - Added `DELETE /sandboxRules/{ruleId}` to delete the Sandbox policy rule based on the specified ID.

ZIA DNS Control Rules
^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallDnsRules` to retrieve the list of all DNS Control policy rules.
  - Added `GET /firewallDnsRules/{ruleId}` to retrieve the DNS Control policy rule information based on the specified ID.
  - Added `POST /firewallDnsRules` to add a DNS Control policy rules.
  - Added `PUT /firewallDnsRules/{ruleId}` to update the DNS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallDnsRules/{ruleId}` to delete the DNS Control policy rule based on the specified ID.

ZIA IPS Control Rules
^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /firewallIpsRules` to retrieve the list of all IPS Control policy rules.
  - Added `GET /firewallIpsRules/{ruleId}` to retrieve the IPS Control policy rule information based on the specified ID.
  - Added `POST /firewallIpsRules` to add a IPS Control policy rule.
  - Added `PUT /firewallIpsRules/{ruleId}` to update the IPS Control policy rule configuration for the specified ID.
  - Added `DELETE /firewallIpsRules/{ruleId}` to delete the IPS Control policy rule based on the specified ID.

ZIA File Type Control Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /fileTypeRules` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/lite` to retrieve the list of all File Type Control policy rules.
  - Added `GET /fileTypeRules/{ruleId}` to retrieve the File Type Control policy rule information based on the specified ID.
  - Added `POST /fileTypeRules` to add a File Type Control policy rule.
  - Added `PUT /fileTypeRules/{ruleId}` to update the File Type Control policy rule configuration for the specified ID.
  - Added `DELETE /fileTypeRules/{ruleId}` to delete the File Type Control policy rule based on the specified ID.

ZIA Forwarding Control Policy - Proxy Gateways
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /proxyGateways` to retrieve the proxy gateway information.
  - Added `GET /proxyGateways/lite` to retrieve the name and ID of the proxy.

ZIA Cloud Nanolog Streaming Service (NSS)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /nssFeeds` to retrieve the cloud NSS feeds.
  - Added `GET /nssFeeds/{feedId}` to retrieve information about cloud NSS feed based on the specified ID.
  - Added `POST /nssFeeds` to add a new cloud NSS feed.
  - Added `PUT /nssFeeds/{feedId}` to update cloud NSS feed configuration based on the specified ID.
  - Added `DELETE /nssFeeds/{feedId}` to delete cloud NSS feed configuration based on the specified ID.
  - Added `GET /nssFeeds/feedOutputDefaults` to retrieve the default cloud NSS feed output format for different log types.
  - Added `GET /nssFeeds/testConnectivity/{feedId}` to test the connectivity of cloud NSS feed based on the specified ID
  - Added `POST /nssFeeds/validateFeedFormat` to validates the cloud NSS feed format and returns the validation result

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/advancedThreatSettings` to retrieve the advanced threat configuration settings.
  - Added `PUT /cyberThreatProtection/advancedThreatSettings` to update the advanced threat configuration settings.
  - Added `GET /cyberThreatProtection/maliciousUrls` to retrieve the malicious URLs added to the denylist in the Advanced Threat Protection (ATP) policy
  - Added `PUT /cyberThreatProtection/maliciousUrls` to updates the malicious URLs added to the denylist in ATP policy
  - Added `GET /cyberThreatProtection/securityExceptions` to retrieves information about the security exceptions configured for the ATP policy
  - Added `PUT /cyberThreatProtection/securityExceptions` to update security exceptions for the ATP policy

ZIA Advanced Threat Protection Policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cyberThreatProtection/atpMalwareInspection` to retrieve the traffic inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareInspection` to update the traffic inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/atpMalwareProtocols` to retrieve the protocol inspection configurations of Malware Protection policy
  - Added `PUT /cyberThreatProtection/atpMalwareProtocols` to update the protocol inspection configurations of Malware Protection policy.
  - Added `GET /cyberThreatProtection/malwareSettings` to retrieve the malware protection policy configuration details
  - Added `PUT /cyberThreatProtection/malwareSettings` to update the malware protection policy configuration details.
  - Added `GET /cyberThreatProtection/malwarePolicy` to retrieve information about the security exceptions configured for the Malware Protection policy
  - Added `PUT /cyberThreatProtection/malwarePolicy` to update security exceptions for the Malware Protection policy.

ZIA URL & Cloud App Control Policy Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedUrlFilterAndCloudAppSettings` to retrieve information about URL and Cloud App Control advanced policy settings
  - Added `PUT /advancedUrlFilterAndCloudAppSettings` to update the URL and Cloud App Control advanced policy settings

ZIA Authentication Settings
^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /authSettings` to retrieve the organization's default authentication settings information, including authentication profile and Kerberos authentication information.
  - Added `GET /authSettings/lite` to retrieve organization's default authentication settings information.
  - Added `PUT /authSettings` to update the organization's default authentication settings information.

ZIA Advanced Settings
^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /advancedSettings` to retrieve information about the advanced settings.
  - Added `PUT /advancedSettings` to update the advanced settings configuration.

ZIA Cloud Applications
^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /cloudApplications/policy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the DLP rules, Cloud App Control rules, Advanced Settings, Bandwidth Classes, and File Type Control rules.
  - Added `GET /cloudApplications/sslPolicy` Retrieves a list of Predefined and User Defined Cloud Applications associated with the SSL Inspection rules.

ZIA Shadow IT Report
^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
- Added `PUT /cloudApplications/bulkUpdate` To Update application status and tag information for predefined or custom cloud applications based on the IDs specified
- Added `GET /cloudApplications/lite` Gets the list of predefined and custom cloud applications
- Added `GET /customTags` Gets the list of custom tags available to assign to cloud applications
- Added `POST /shadowIT/applications/export` Export the Shadow IT Report (in CSV format) for the cloud applications recognized by Zscaler based on their usage in your organization.
- Added `POST /shadowIT/applications/{entity}/exportCsv` Export the Shadow IT Report (in CSV format) for the list of users or known locations identified with using the cloud applications specified in the request.

ZIA Remote Assistance Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /remoteAssistance` to retrieve information about the Remote Assistance option.
  - Added `PUT /remoteAssistance` to update information about the Remote Assistance option. Using this option, you can allow Zscaler Support to access your organization's ZIA Admin Portal for a specified time period to troubleshoot issues.

ZIA Organization Details
^^^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /orgInformation` to retrieve detailed organization information, including headquarter location, geolocation, address, and contact details.
  - Added `GET /orgInformation/lite` to retrieve minimal organization information.
  - Added `GET /subscriptions` to retrieve information about the list of subscriptions enabled for your tenant. Subscriptions define the various features and levels of functionality that are available to your organization.

ZIA End User Notification
^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /eun` to retrieve information browser-based end user notification (EUN) configuration details.
  - Added `PUT /eun` to update the browser-based end user notification (EUN) configuration details.

ZIA Admin Audit Logs
^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /auditlogEntryReport` to retrieve the status of a request for an audit log report.
  - Added `POST /auditlogEntryReport` to create an audit log report for the specified time period and saves it as a CSV file.
  - Added `DELETE /auditlogEntryReport` to cancel the request to create an audit log report.
  - Added `GET /auditlogEntryReport/download` to download the most recently created audit log report.

ZIA Extranets
^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /extranet` to retrieve the list of extranets configured for the organization
  - Added `GET /extranet/lite` Retrieves the name-ID pairs of all extranets configured for an organization
  - Added `GET /extranet/{Id}` Retrieves information about an extranet based on the specified ID.
  - Added `POST /extranet` Adds a new extranet for the organization.
  - Added `PUT /extranet/{Id}` Updates an extranet based on the specified ID
  - Added `DELETE /extranet/{Id}` Deletes an extranet based on the specified ID

ZIA IOT Endpoint
^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA IOT API Endpoints:
  - Added `GET /iotDiscovery/deviceTypes` Retrieve the mapping between device type universally unique identifier (UUID) values and the device type names for all the device types supported by the Zscaler AI/ML.
  - Added `GET /iotDiscovery/categories` Retrieve the mapping between the device category universally unique identifier (UUID) values and the category names for all the device categories supported by the Zscaler AI/ML. The parent of device category is device type.
  - Added `GET /iotDiscovery/classifications` Retrieve the mapping between the device classification universally unique identifier (UUID) values and the classification names for all the device classifications supported by Zscaler AI/ML. The parent of device classification is device category.
  - Added `GET /iotDiscovery/deviceList` Retrieve a list of discovered devices with the following key contexts, IP address, location, ML auto-label, classification, category, and type.

ZIA 3rd-Party App Governance
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
  - Added `GET /apps/app` to search the 3rd-Party App Governance App Catalog by either app ID or URL.
  - Added `POST /apps/app` to submis an app for analysis in the 3rd-Party App Governance Sandbox.
  - Added `GET /apps/search` to search for an app by name. Any app whose name contains the search term (appName) is returned.
  - Added `GET /app_views/list` to retrieve the list of custom views that you have configured in the 3rd-Party App Governance.
  - Added `GET /app_views/{appViewId}/apps` to retrieves all assets (i.e., apps) that are related to a specified argument (i.e., custom view).

ZIA Admin Role Endpoints
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZIA API Endpoints:
    - Added `GET /adminRoles/{roleId}` Retrieves the admin role based on the specified ID
    - Added `GET /adminRoles/lite` Retrieves a name and ID dictionary of all admin roles. The list only includes the name and ID for all admin roles.
    - Added `POST /adminRoles` Adds an admin role.
    - Added `PUT /adminRoles/{roleId}` Updates the admin role based on the specified ID.
    - Added `DELETE /adminRoles/{roleId}` Deletes the admin role based on the specified ID.

ZPA Credential Pool (New)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added new ZPA endpoint:
  - Added `GET /credential-pool` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}` Gets the privileged credential pool details for the specified customer.
  - Added `GET /credential-pool/{id}/credential` Given Privileged credential pool id gets mapped privileged credential info
  - Added `POST /credential-pool` Adds a new privileged credential pool for the specified customer.
  - Added `PUT /credential-pool/{id}` Updates the existing credential pool for the specified customer.
  - Added `DELETE /credential-pool/{id}` Updates the existing credential pool for the specified customer.

ZWA - Zscaler Workflow Automation (NEW)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added new ZWA endpoint:
  - Added `GET /dlp/v1/incidents/transactions/{transactionId}` Gets the list of all DLP incidents associated with the transaction ID
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}` Gets the DLP incident details based on the incident ID.
  - Added `DELETE /dlp/v1/incidents/{dlpIncidentId}` Deletes the DLP incident for the specified incident ID.
  - Added `GET /dlp/v1/incidents{dlpIncidentId}/change-history` Gets the details of updates made to an incident based on the given ID and timeline.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/tickets` Gets the information of the ticket generated for the incident. For example, ticket type, ticket ID, ticket status, etc.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/incident-groups/search` Filters a list of DLP incident groups to which the specified incident ID belongs.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/close` Updates the status of the incident to resolved and closes the incident with a resolution label and a resolution code.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/notes` Adds notes to the incident during updates or status changes.
  - Added `POST /dlp/v1/incidents/{dlpIncidentId}/labels` Assign lables (a label name and it's associated value) to DLP incidents.
  - Added `POST /dlp/v1/incidents/search` Filters DLP incidents based on the given time range and the field values.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/triggers` Downloads the actual data that triggered the incident.
  - Added `GET /dlp/v1/incidents/{dlpIncidentId}/evidence` Gets the evidence URL of the incident.

Cloud & Branch Connector - OneAPI Support
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Cloud & Branch Connector package is now compatible with OneAPI and Legacy API framework. Please refer to README for details.
(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Cloud & Branch Connector package has been renamed from `zcon` to `ztw`

ZTW Policy Management
^^^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ecRules/ecRdr` Retrieves the list of traffic forwarding rules.
    - Added `PUT /ecRules/ecRdr/{ruleId}` Updates a traffic forwarding rule configuration based on the specified ID.
    - Added `POST /ecRules/ecRdr` Creates a new traffic forwarding rule.
    - Added `GET /ecRules/ecRdr/count` Retrieves the count of traffic forwarding rules available in the Cloud & Branch Connector Admin Portal.

ZTW Policy Resources
^^^^^^^^^^^^^^^^^^^^^

(`#255 <https://github.com/zscaler/zscaler-sdk-python/pull/255>`_) - Added the following new ZTW API Endpoints:
    - Added `GET /ipSourceGroups` Retrieves the list of source IP groups.
    - Added `GET /ipSourceGroups/lite` Retrieves the list of source IP groups. This request retrieves basic information about the source IP groups, such as name and ID. For extensive details, use the GET /ipSourceGroups request.
    - Added `POST /ipSourceGroups` Adds a new custom source IP group.
    - Added `DELETE /ipSourceGroups/{ipGroupId}` Deletes a source IP group based on the specified ID.
    - Added `GET /ipDestinationGroups` Retrieves the list of destination IP groups.
    - Added `GET /ipDestinationGroups/lite` Retrieves the list of destination IP groups. This request retrieves basic information about the destination IP groups, ID, name, and type. For extensive details, use the GET /ipDestinationGroups request.
    - Added `POST /ipDestinationGroups` Adds a new custom destination IP group.
    - Added `DELETE /ipDestinationGroups/{ipGroupId}` Deletes the destination IP group based on the specified ID. Default destination groups that are automatically created cannot be deleted.
    - Added `GET /ipGroups` Retrieves the list of IP pools.
    - Added `GET /ipGroups/lite` Retrieves the list of IP pools. This request retrieves basic information about the IP pools, such as name and ID. For extensive details, use the GET /ipGroups request.
    - Added `POST /ipGroups` Adds a new custom IP pool.
    - Added `DELETE /ipGroups/{ipGroupId}` Deletes an IP pool based on the specified ID.
    - Added `GET /networkServices` Retrieves the list of all network services. The search parameters find matching values within the name or description attributes.
    - Added `POST /networkServices` Creates a new network service.
    - Added `PUT /networkServices/{serviceId}` Updates the network service information for the specified service ID.
    - Added `DELETE /networkServices/{serviceId}` Deletes the network service for the specified ID.
    - Added `GET /networkServicesGroups` Retrieves the list of network service groups.
    - Added `GET /zpaResources/applicationSegments` Retrieves the list of ZPA application segments that can be configured in traffic forwarding rule criteria.

0.10.7 (April,15 2025)

Notes
^^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------

* (`254 <https://github.com/zscaler/zscaler-sdk-python/pull/254>`_) Added retry-status code `408` to prevent random timeouts during unforseen issues.


0.10.6 (April,8 2025)

Notes
^^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------

* Fixed `_create_conditions_v1` in ZPA `policies` package to ensure proper `conditions` block configuration (`253 <https://github.com/zscaler/zscaler-sdk-python/pull/253>`_)
* Included new ZPA `policies` `object_types`. `RISK_FACTOR_TYPE` and `CHROME_ENTERPRISE`. (`253 <https://github.com/zscaler/zscaler-sdk-python/pull/253>`_)

0.10.5 (March,13 2025)

Notes
^^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------

* (`251 <https://github.com/zscaler/zscaler-sdk-python/pull/251>`_) - Enhanced `pac_files` function resources.
  - `clone_pac_file` - The function pre-checks if total number of pac file versions within a specific pac file is == 10. If so, it triggers a error requiring the use of the parameter/attribute `delete_version`.
    
**NOTE** A maximum of 10 pac file versions is supported. If the total limit is reached you must explicitly indicate via the `delete_version` parameter which version must be removed prior to invoking the `clone_pac_file` method again.

  - `update_pac_file` - The function now validates the current `pac_version_status` prior to attempting an update. The API endpoint behind the `update_pac_file` method requires the `pac_version_status` to have specific value in order to accept the call.

* (`251 <https://github.com/zscaler/zscaler-sdk-python/pull/251>`_) Fixed `ZIAClientHelper` to prevent KeyError issues during time expiry check.
* (`251 <https://github.com/zscaler/zscaler-sdk-python/pull/251>`_) - Fixed `cloud_apps.list_apps` function to support new pagination parameters `page_number` and `limit`
* (`251 <https://github.com/zscaler/zscaler-sdk-python/pull/251>`_) - Fixed pagination for `devices.list_devices` to support new pagination paramters.

0.10.4 (January,9 2025)

Notes
^^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------

* Fixed pagination parameters on ZIA `cloud_apps` resource. Cloud Apps use the following parameters during pagination: `limit` and `page_number`. (`237 <https://github.com/zscaler/zscaler-sdk-python/pull/237>`_) 

0.10.3 (January,8 2025)

Notes
^^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------

* Added missing `cloud_apps` property resource to ZIA package. (`235 <https://github.com/zscaler/zscaler-sdk-python/pull/235>`_) 

0.10.2 (January,6 2025)

Notes
^^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------

* (`231 <https://github.com/zscaler/zscaler-sdk-python/pull/231>`_) Improved ZIA pagination logic to enhance flexibility and address user-reported issues. The changes include:
  - Fixed behavior where `pagesize` was being ignored, defaulting to 100. The SDK now respects the user-specified `pagesize` value within API limits (100-10,000).
  - Added explicit handling for the `page` parameter. When provided, the SDK fetches data from only the specified page without iterating through all pages.
  - Updated docstrings and documentation to clarify the correct usage of `page` and `pagesize` parameters.

0.10.1 (December,18 2024)

Notes
^^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------

* Fixed ZPA policy condition template to support object_type aggregation. (`225 <https://github.com/zscaler/zscaler-sdk-python/pull/225>`_)
* Fixed ZIA PAC file `list_pac_files` docstring documentation. (`225 <https://github.com/zscaler/zscaler-sdk-python/pull/225>`_)

0.10.0 (November,15 2024)

Notes
^^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
------------

ZIA Pac Files
^^^^^^^^^^^^^

* Added `GET /pacFiles` to Retrieves the list of all PAC files which are in deployed state.(`203 <https://github.com/zscaler/zscaler-sdk-python/pull/203>`_)
* Added `GET /pacFiles/{pacId}/version` to Retrieves all versions of a PAC file based on the specified ID. (`203 <https://github.com/zscaler/zscaler-sdk-python/pull/203>`_)
* Added `GET /pacFiles/{pacId}/version/{pacVersion}` to Retrieves a specific version of a PAC file based on the specified ID. (`203 <https://github.com/zscaler/zscaler-sdk-python/pull/203>`_)
* Added `POST /pacFiles` to Adds a new custom PAC file.(`203 <https://github.com/zscaler/zscaler-sdk-python/pull/203>`_)
* Added `DELETE /pacFiles/{pacId}` to Deletes an existing PAC file including all of its versions based on the specified ID.(`203 <https://github.com/zscaler/zscaler-sdk-python/pull/203>`_)
* Added `PUT /pacFiles/{pacId}/version/{pacVersion}/action/{pacVersionAction}` to Performs the specified action on the PAC file version and updates the file status.(`203 <https://github.com/zscaler/zscaler-sdk-python/pull/203>`_)
* Added `POST /pacFiles/validate` to send the PAC file content for validation and returns the validation result.(`203 <https://github.com/zscaler/zscaler-sdk-python/pull/203>`_)
* Added `POST /pacFiles/{pacId}/version/{clonedPacVersion}` to Adds a new PAC file version by branching an existing version based on the specified ID. (`203 <https://github.com/zscaler/zscaler-sdk-python/pull/203>`_)

0.9.7 (November,1 2024)

Notes
^^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------

* Fixed ZPA Policy Set Controller complex Conditions template to support inner `AND/OR` operators (`199 <https://github.com/zscaler/zscaler-sdk-python/pull/199>`_). Issue (`198 <https://github.com/zscaler/zscaler-sdk-python/issues/198>`_)


0.9.6 (October,28 2024)

Notes
^^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------

* Fixed ZPA Policy Set Controller Conditions template to support nested conditions and operators (`194 <https://github.com/zscaler/zscaler-sdk-python/pull/194>`_)
* Fixed ZIA pagination by introducing the custom `get_paginated_data` function (`194 <https://github.com/zscaler/zscaler-sdk-python/pull/194>`_)


0.9.5 (October, 9 2024)

Notes
^^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------

* Fixed ZPA App Connector and Service Edge Bulk Delete functions due to return error (`182 <https://github.com/zscaler/zscaler-sdk-python/pull/182>`_)
* Deprecated the ZIA function `get_location_group_by_name`. Users must use Use `list_location_groups(name=group_name)` instead going forward. (`182 <https://github.com/zscaler/zscaler-sdk-python/pull/182>`_)

0.9.4 (October, 3 2024)
-------------------------

Notes
^^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------

* Fixed ZPA Microtenant Update method response processing.  (`173 <https://github.com/zscaler/zscaler-sdk-python/pull/173>`_)
* Fixed ZIA `check_static_ip` text parsing  (`173 <https://github.com/zscaler/zscaler-sdk-python/pull/173>`_)

0.9.3 (September, 16 2024)
---------------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------

* Added function `list_version_profiles` to ZPA `connectors` package  (`156 <https://github.com/zscaler/zscaler-sdk-python/pull/156>`_)

0.9.2 (August, 31 2024)
------------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
----------


- Added Zscaler Mobile Admin Portal package (`#154 <https://github.com/zscaler/zscaler-sdk-python/pull/154>`_)

0.9.1 (August, 31 2024)
------------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
------------

Zscaler Mobile Portal
^^^^^^^^^^^^^^^^^^^^^^^^^^^

- Added Zscaler Mobile Admin Portal package(`#142 <https://github.com/zscaler/zscaler-sdk-python/pull/142>`_)

0.9.0 (August, 23 2024)
------------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
------------

ZPA Segment Group
^^^^^^^^^^^^^^^^^^^^^^^^^^^

- Added new ZPA PUT v2 Endpoint for Segment Group Updates (`#136 <https://github.com/zscaler/zscaler-sdk-python/pull/136>`_)

0.8.0 (August, 17 2024)
------------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
------------

ZIA Cloud App Control Rules
^^^^^^^^^^^^^^^^^^^^^^^^^^^

- Added new ZIA Cloud App Control Rule and URL Domain Review Endpoints (`#132 <https://github.com/zscaler/zscaler-sdk-python/pull/132>`_)

0.7.0 (July, 26 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
------------

ZIA Cloud App Control Rules
^^^^^^^^^^^^^^^^^^^^^^^^^^^

- `GET /webApplicationRules/{rule_type}` to Get the list of Web Application Rule by type (`#135 <https://github.com/zscaler/zscaler-sdk-python/pull/135>`_)
- `GET /webApplicationRules/{rule_type}/{ruleId}` to Get a Web Application Rule by type and id (`#135 <https://github.com/zscaler/zscaler-sdk-python/pull/135>`_)
- `POST /webApplicationRules/{rule_type}` to Adds a new Web Application rule (`#135 <https://github.com/zscaler/zscaler-sdk-python/pull/135>`_)
- `PUT /webApplicationRules/{rule_type}/{ruleId}` to Update a new Web Application rule (`#135 <https://github.com/zscaler/zscaler-sdk-python/pull/135>`_)
- `DELETE /webApplicationRules/{rule_type}/{ruleId}` to Delete a new Web Application rule (`#135 <https://github.com/zscaler/zscaler-sdk-python/pull/135>`_)

ZIA URL Categories
^^^^^^^^^^^^^^^^^^

- Added `review_domains_post` function `POST /urlCategories/review/domains` to find matching entries present in existing custom URL categories. (`#132 <https://github.com/zscaler/zscaler-sdk-python/pull/132>`_)
- Added `review_domains_put` function `PUT /urlCategories/review/domains` to Add the list of matching URLs fetched by POST /urlCategories/review/domains to the specified custom URL categories. (`#132 <https://github.com/zscaler/zscaler-sdk-python/pull/132>`_)
- Added new attribute `urlCategories2` to `urlfilteringrules` package. See (`Zscaler Release Notes <https://help.zscaler.com/zia/release-upgrade-summary-2024#:~:text=Filtering%20Policy.-,Update%20to%20Cloud%20Service%20API,-The%20UrlFilteringRule%20model>`_)(`#132 <https://github.com/zscaler/zscaler-sdk-python/pull/132>`_)

Data Loss Prevention
^^^^^^^^^^^^^^^^^^^^

- Added `list_dict_predefined_identifiers` function `GET /dlpDictionaries/{dictId}/predefinedIdentifiers` to retrieves the list of identifiers that are available for selection in the specified hierarchical DLP dictionary.(`#132 <https://github.com/zscaler/zscaler-sdk-python/pull/132>`_)
- Added `validate_dlp_expression` function `GET /dlpEngines/validateDlpExpr` to Validates a DLP engine expression.(`#132 <https://github.com/zscaler/zscaler-sdk-python/pull/132>`_)
- Added `list_edm_schemas` function `GET /dlpExactDataMatchSchemas` to retrieves a list of ZIA DLP Exact Data Match Schemas.(`#132 <https://github.com/zscaler/zscaler-sdk-python/pull/132>`_)
- Added `list_edm_schema_lite` function `GET /dlpExactDataMatchSchemas` to retrieves a list of active EDM templates (or EDM schemas) and their criteria (or token details), only.(`#132 <https://github.com/zscaler/zscaler-sdk-python/pull/132>`_)

0.6.2 (July, 19 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
^^^^^^^^^

- Fixed ZPA Resources and ZIA is_expired method  (`#125 <https://github.com/zscaler/zscaler-sdk-python/pull/125>`_)

0.6.1 (July, 4 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
^^^^^^^^^

- Fixed ZPA Pagination pagesize parameter to the maximum supported of `500`  (`#118 <https://github.com/zscaler/zscaler-sdk-python/pull/118>`_)
- Fixed ZIA Isolation Profile method misconfiguration (`#118 <https://github.com/zscaler/zscaler-sdk-python/pull/118>`_)

Enhancements
^^^^^^^^^^^^

- Added the following new ZIA location management endpoints (`#118 <https://github.com/zscaler/zscaler-sdk-python/pull/118>`_)
    - `locations/bulkDelete`
    - `locations/groups/count`

0.6.0 (June, 28 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
^^^^^^^^^^^^

- Added ZDX Endpoints, Tests and Examples (`#116 <https://github.com/zscaler/zscaler-sdk-python/pull/116>`_)

0.5.2 (June, 24 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
^^^^^^^^^

- Added and Fixed ZIA integration tests. (`#113 <https://github.com/zscaler/zscaler-sdk-python/pull/113>`_)

0.5.1 (June, 20 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
^^^^^^^^^

- Added and Fixed ZIA integration tests. (`#112 <https://github.com/zscaler/zscaler-sdk-python/pull/112>`_)

0.5.0 (June, 19 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
^^^^^^^^^

- Fixed ZIA `forwarding_control` nested attribute formatting. (`#111 <https://github.com/zscaler/zscaler-sdk-python/pull/111>`_)
- Fixed ZIA `zpa_gateway` nested attribute formatting. (`#111 <https://github.com/zscaler/zscaler-sdk-python/pull/111>`_)

0.4.0 (June, 07 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
^^^^^^^^^^^^

- Added support to ZPA Microtenant endpoints. (`#105 <https://github.com/zscaler/zscaler-sdk-python/pull/105>`_)

0.3.1 (May, 29 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
^^^^^^^^^^^^

- Enhanced zpa rate-limit with retry-after header tracking (`#100 <https://github.com/zscaler/zscaler-sdk-python/pull/100>`_)

0.3.0 (May, 25 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
^^^^^^^^^^^^

- Added support the zpa policy set v2 endpoints (`#96 <https://github.com/zscaler/zscaler-sdk-python/pull/96>`_)

0.2.0 (May, 14 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
^^^^^^^^^^^^

- Added Cloud Browser Isolation Endpoints and Tests (`#86 <https://github.com/zscaler/zscaler-sdk-python/pull/86>`_)

0.1.8 (May, 06 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Enhancements
^^^^^^^^^^^^

- Fixed privileged remote access add_portal method return response (`#86 <https://github.com/zscaler/zscaler-sdk-python/pull/86>`_)

0.1.7 (May, 06 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Internal Changes
^^^^^^^^^^^^^^^^

- Upgraded python-box to v7.1.1

0.1.6 (April, 30 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Internal Changes
^^^^^^^^^^^^^^^^

- Added CodeCov workflow step. (`#83 <https://github.com/zscaler/zscaler-sdk-python/pull/83>`_)

0.1.5 (April, 26 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
^^^^^^^^^

- Update ZPA LSS clientTypes and log formats to new lss v2 endpoint. (`#77 <https://github.com/zscaler/zscaler-sdk-python/pull/77>`_)

0.1.4 (April, 26 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
^^^^^^^^^

- Fixed ZPA Connector Schedule functions due to endpoint handler change. (`#76 <https://github.com/zscaler/zscaler-sdk-python/pull/76>`_)

0.1.3 (April, 24 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Internal Changes
^^^^^^^^^^^^^^^^

- Removed .devcontainer directory and updated makefile. (`#75 <https://github.com/zscaler/zscaler-sdk-python/pull/75>`_)
- Transition from setup.py to Poetry (`#75 <https://github.com/zscaler/zscaler-sdk-python/pull/75>`_)

0.1.2 (April, 20 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Bug Fixes
^^^^^^^^^

- Fixed ZIA `list_dlp_incident_receiver` method to return proper `Box` response (`#67 <https://github.com/zscaler/zscaler-sdk-python/pull/67>`_)
- Fixed ZIA sandbox `get_file_hash_count` to properly parse the API response (`#67 <https://github.com/zscaler/zscaler-sdk-python/pull/67>`_)
- Removed pre-shared-key randomization from `add_vpn_credential` (`#67 <https://github.com/zscaler/zscaler-sdk-python/pull/67>`_)

0.1.1 (April, 19 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Internal Changes
^^^^^^^^^^^^^^^^

- Refactored `setup.py` for better packaging and improved long description through README.md (`#57 <https://github.com/zscaler/zscaler-sdk-python/pull/57>`_)
- Refactored Integration Tests by removing `async` decorators (`#63 <https://github.com/zscaler/zscaler-sdk-python/pull/63>`_)

0.1.0 (April, 18 2024)
----------------------

Notes
^^^^^

- Python Versions: **v3.8, v3.9, v3.10, v3.11**

Internal Changes
^^^^^^^^^^^^^^^^

- 🎉 **Initial Release** 🎉