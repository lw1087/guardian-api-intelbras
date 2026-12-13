# Changelog

## [1.0.8] - 2026-12-13

### Changed
- Reverted the 1.0.6/1.0.7 per-poll connection release for eletrificadores:
  the add-on keeps its persistent connection again (1 s status, immediate
  commands). To use the official Intelbras app, stop the add-on (e.g. with
  its Supervisor switch in HA) and start it again afterwards.

## [1.0.7] - 2026-12-13

### Fixed
- 1.0.6 did not take effect on panels polled through the ISECNet V2 status
  path, which reports the eletrificador flag but not the model code: detect
  shared-connection devices from the status' eletrificador flag too.

## [1.0.6] - 2026-12-13

### Fixed
- Electric fence (ELC 6012 NET/IND): the panel accepts one app connection at a
  time, and the add-on kept its connection open permanently (HA polls every
  second), so the official Intelbras apps could not connect. For these models
  the connection is now released after every poll and command, and status is
  refreshed at most every 10 s (cached in between).

## [1.0.5] - 2026-12-10

### Fixed
- Electric fence (ELC 6012 NET): the "Choque" switch sent the arm/disarm
  command to all partitions (0xFF), so it also armed/disarmed the alarm. It
  now targets only the shock partition (1). If the panel refuses that
  (NACK), it falls back to the previous all-partitions command and logs a
  warning.

## [1.0.4] - 2026-12-10

### Fixed
- Integration: when Home Assistant started before the add-on answered, the
  session check failed with a connection error, the stored session was
  discarded and a re-authentication was requested although the middleware
  still held a valid session. The setup now retries until the middleware is
  reachable and only asks to re-authenticate when it rejects the session.

## [1.0.3] - 2026-12-08

### Fixed
- On every start the add-on re-downloaded the Home Assistant integration from
  the upstream `bobaoapae` repository, overwriting the version installed from
  this fork (e.g. via HACS). It now downloads from this fork.

## [1.0.2] - 2026-12-08

### Fixed
- The API (`/api/v1/health`, `/docs`) reported a hardcoded `1.0.0`; it now
  reports the installed add-on version.

## [1.0.1] - 2026-12-08

### Fixed
- Sessions are now stored in the add-on's persistent `/data` folder (`DATA_PATH`)
  instead of `/app/data` inside the image, which was wiped on every add-on
  restart/update and forced a re-authentication in Home Assistant.

## [1.0.0] - 2024-01-25

### Added
- Initial release
- OAuth 2.0 authentication with Intelbras Cloud
- ISECNet protocol implementation for direct panel communication
- Real-time status sync (arm/disarm, zones, triggers)
- Zone management with custom friendly names
- Device password storage for auto-sync
- Support for alarm panels (AMT, ANM series)
- Support for electric fences (ELC series)
- Web UI for testing and configuration
- REST API endpoints for Home Assistant integration
