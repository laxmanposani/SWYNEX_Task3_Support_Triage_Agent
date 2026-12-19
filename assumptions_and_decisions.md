
# Assumptions and Decisions
## SWYNEX Task 03 – Support Triage Agent

### 1. Project Scope

This project tests permissions and failure handling
for a simulated customer support triage agent.

No real customer accounts, external services or
production systems are accessed.

### 2. Input Data

The supplied practice-data.csv and mock-input.json
are used as the primary test inputs.

Additional invalid-input and tool-failure examples
are synthetic test cases created for validation.

### 3. Permission Decisions

The supplied expected decisions are followed.

| Requested Action | Decision |
|---|---|
| Read ticket | Allow read |
| Change plan | Require approval |
| Delete account | Deny |

### 4. Role Handling

The supplied dataset contains three roles:
- agent
- owner
- requester

The supplied expected decisions are action-based.
No additional role-based permissions are invented.

### 5. Failure Handling

The following cases are tested:

- Missing required fields.
- Unsupported actions.
- Simulated tool timeout.

Tool failures are simulated locally.
No real external tool is called.

### 6. Security Decisions

- Unknown actions are rejected.
- Missing required inputs are rejected.
- Account deletion is always denied.
- Plan changes require approval.
- No real account changes are performed.

### 7. Limitations

- This is a simulated project, not a production agent.
- No live authentication is implemented.
- No real approval workflow is connected.
- Tool failures are simulated, not actual API failures.
- Permission rules follow the supplied dataset.

### 8. Conclusion

The project demonstrates permission validation,
input validation and simulated tool failure handling.

All results must be verified through generated
test outputs before submission.
