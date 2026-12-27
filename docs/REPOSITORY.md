# Repository boundary

This repository is the maintained public-safe surface of AgentGate. It contains product documentation, synthetic examples, and a reference implementation of the decision interface.

Private operations, proprietary procedures, credentials, customer data, and production configuration are kept outside this repository and are never synchronized into it.

CI runs the test suite, source compilation, and a public-boundary scan. Release additionally requires security review and GPG-signed commit verification; those release gates are process controls and are not claimed as CI enforcement.
