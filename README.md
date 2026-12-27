sa-tarsnap
==========

[![Build Status](https://github.com/softasap/sa-tarsnap/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa-tarsnap/actions?query=workflow%3ACI)

Tarsnap is a secure online backup service for UNIX-like operating systems, including BSD, Linux and OS X. Created in 2008 by Colin Percival, Tarsnap encrypts and stores data in Amazon S3. The service is designed for efficiency, only uploading and storing data that has directly changed since the last backup.[2] Its security keys are known only to the user.
It was developed and debugged, with input solicited from bug-bounty hunters, to try to find vulnerabilities. An inadvertent yet serious nonce-reuse vulnerability was found by this process and fixed in 2011.

The role installs the tarsnap **client** (binary + initial config sample at
`/usr/local/etc/tarsnap.conf`). It does not create machine keys or run
backups — tarsnap needs a registered key (see the usage section below).

Supported platforms: Ubuntu (jammy, noble), Debian (bookworm, trixie),
Rocky Linux 9, Alpine 3.19+. Ubuntu/Debian install from the official
pkg.tarsnap.com apt repository; Rocky/Alpine build the client from the
official source tarball (no distro package exists).

Example of usage (all parameters are optional)

Simple

```
  roles:
    - {
        role: "sa-tarsnap"
      }
```

Advanced:

```
  roles:
    - {
        role: "sa-tarsnap",
        tarsnap_install_method: "source",
        tarsnap_version: "1.0.41"
      }
```

Role variables (defaults, see `defaults/main.yml`):

| Variable | Default | Purpose |
|----------|---------|---------|
| `tarsnap_install_method` | `repo` | `repo` (apt repository, Debian/Ubuntu) or `source` (build from tarball) |
| `tarsnap_version` | `'1.0.41'` | Client release — used only by the source method |
| `tarsnap_bin_path` | method-dependent | `/usr/local/bin/tarsnap` (source) or `/usr/bin/tarsnap` (repo) |
| `tarsnap_config_path` | `/usr/local/etc/tarsnap.conf` | Where the config sample is seeded |
| `tarsnap_build_dependencies` | per-family map | Build deps for the source method (Debian / RedHat / Alpine) |


Basic tarsnap usage
===================

Generate key, if you don't have any

```bash
tarsnap-keygen --keyfile ~/tarsnap.key --user v@gmail.com --machine mypc
```


backup routine  tarsnap_backup.sh

```bash
#!/bin/bash

/usr/local/bin/tarsnap -P -c --cachedir ~/cache/ --keyfile ~/tarsnap.key -f "$(uname -n)-$(date +%Y-%m-%d_%H-%M-%S)" data

```

restore routine  tarsnap_restore.sh

```bash
#!/bin/bash
ARCHIEVE=${1}
TARGET_DIR=${2-.}
mkdir -p $TARGET_DIR
tarsnap --cachedir ~/cache/ --keyfile ~/tarsnap.key -p -x -f $ARCHIEVE -C $TARGET_DIR

```

List archieves  tarsnap_list.sh

```bash
#!/bin/bash
/usr/local/bin/tarsnap --cachedir ~/cache/ --keyfile ~/tarsnap.key --list-archives | sort
```


Delete archieve by name  tarsnap_delete.sh

```bash
#!/bin/bash
ARCHIEVE=${1-do-galaxy-2016-11-14_16-59-26}
tarsnap --cachedir ~/cache/ --keyfile ~/tarsnap.key -d -f $ARCHIEVE
```

Delete all archieves associated with key  tarsnap_nuke.sh

```bash
#!/bin/bash
tarsnap --cachedir ~/cache/ --keyfile ~/tarsnap.key --nuke
```


Testing (molecule)
------------------

Tests run through the repo Poetry environment (molecule 25.1.0, ansible 2.18.x):

```
poetry install
make molecule-libvirt    # full cycle: ubuntu2404, debian13, rocky9, alpine319 (KVM/libvirt)
make molecule-docker     # full cycle: geerlingguy ubuntu2404 + ubuntu2604 containers
```

Install-method coverage across the matrix: ubuntu2404 + debian13 use the
official apt repository; rocky9 and alpine319 build from the source tarball
(no tarsnap package exists for EL/musl). The docker scenario is what GitHub
Actions runs (no KVM on runners). Molecule verifies the client install and
config layout — never real backups (they need a registered key).

CI/CD
-----

`.github/workflows/ci.yml` lints (yamllint + ansible-lint, via the Poetry env)
and runs the docker molecule scenario on pushes to master/develop and PRs.
`.github/workflows/release.yml` imports the role into Ansible Galaxy on
version tags and refreshes the legacy `sa-tarsnap` galaxy name — it needs the
`GALAXY_API_KEY` repository secret (sync with `make galaxy-secret`).

Usage with ansible galaxy workflow
----------------------------------

If you installed the `sa_tarsnap` role using the command

`
   ansible-galaxy install softasap.sa_tarsnap
`

the role will be available in the folder `roles/softasap.sa_tarsnap`
(with older galaxy clients: `library/softasap.sa_tarsnap`).
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa_tarsnap"
       }

```


Copyright and license
---------------------

Copyright 2016 - Vyacheslav Voronenko

Code licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) or the [MIT License] (http://opensource.org/licenses/MIT).

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)
