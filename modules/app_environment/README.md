# Application environment module

Called by `envs/dev` and `envs/staging`; this is not a root for deployment. It owns a VPC, derived `/24` subnet, internet gateway and route, security group, EC2 role/profile and a single application instance. See [the reference guide](../../docs/reference-lab.md).

Required inputs: `environment` (`dev` or `staging`), unique `lab_id`, canonical IPv4 `/16` `vpc_cidr`, approved single `allowed_client_cidr` (`/32`), pinned `ami_id`, compatible `instance_type`, and vendored `app_version`. The optional `lab_note` defaults to `baseline`; `dev-trial` changes only the teaching tag on EC2. Other inputs have no defaults. The provider and backend remain in the calling root. Deliberately deriving the subnet removes the unrelated-subnet input possibility. CIDR syntax checks do not prove the address is authorized or nonoverlapping with other networks.

Outputs: `vpc_id`, `subnet_id`, `instance_id`, `app_public_ip`, `health_url`. An output is not a successful health check.

The manifest and matching `health-*.py` files are original teaching fixtures for this reference. Version 1.1.0 demonstrates a pinned promotion without fetching from a mutable URL. The two releases report their own version; the systemd environment sets the environment label. The bootstrap includes executable bytes in user data, checks SHA-256, installs a non-root service and expects Python 3 on the reviewed AMI. Never place secrets in user data. The local tests do not run the bootstrap, create users, write systemd units or contact AWS.
