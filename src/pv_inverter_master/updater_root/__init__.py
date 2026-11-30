# SPDX-License-Identifier: GPL-3.0-only
"""Root-only privileged updater package.

This package is imported ONLY from the pv-inverter-master-updater.service
systemd unit, which runs as root. The main service (pv-inverter-master.service,
User=pv-proxy) MUST NEVER import from this package. The trust boundary is
filesystem-enforced and grep-verifiable.

Allowed imports from pv_inverter_master.*:
    - releases     (read-only constants + layout helpers)
    - recovery     (PendingMarker schema + path constants)
    - state_file

Forbidden:
    - webapp, __main__, context, proxy, distributor, control, updater.*
"""
UPDATER_ROOT_SCHEMA_VERSION = 1
