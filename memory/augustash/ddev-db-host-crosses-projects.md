---
name: ddev-db-host-crosses-projects
description: Every ddev project's database answers to the hostname `db` on the shared ddev_default network, so while a project's own DB container is down its web container reads and writes another running project's database.
metadata:
  type: reference
---

# `db` can be another project's database

ddev puts each project's DB container on two networks: its own `ddev-<name>_default` and the
shared `ddev_default`, with the alias `db` on both. Web containers join both too. While a
project's own DB is up, `db` resolves to it. **While it is down, `db` resolves to every other
running project's database**, and whichever answers takes the queries.

The credentials are `db`/`db`/`db` everywhere, so nothing refuses the connection.

**Seen (2026-12-23, atr + sisal round):**

- atr's DB container was being recreated when a `wp plugin list` ran. atr's WordPress booted
  against local49's database, which has the same `wp_` prefix. Plugins created a table and wrote
  default options, transients and Action Scheduler rows into it. The command looked normal.
- sisal's MariaDB was OOM-killed mid-PHPUnit. The run carried on against other projects, and
  showed only as *"database server version 10.5.29 is less than 10.6"* on a 10.6 project, plus
  logins failing at random.

**What makes the DB go down:** many projects running at once exhaust Docker's memory, and the
kernel kills the largest process, which is a mysqld. `docker ps -a` shows the container
`Exited (137)`. Swap at its limit is the warning.

## How to apply

- After a `ddev restart`, a recreate or a crash, confirm the project's own DB container is up
  before running drush, wp-cli or tests: `docker inspect ddev-<name>-db --format '{{.State.Status}}'`.
- For PHPUnit, name the container so a dead DB fails instead of wandering:
  `SIMPLETEST_DB=mysql://db:db@ddev-<name>-db/db`.
- On WordPress, ddev's regenerated `wp-config-ddev.php` falls back to `db`; the older file named
  `ddev-<name>-db`, which is the safe form.
- To see whether a project was written to, compare
  `select table_name, update_time from information_schema.tables where table_schema='db' order by update_time desc`
  with the time of the outage.
- Short on memory: a temporary `.ddev/mysql/*.cnf` with `innodb_buffer_pool_size=256M` takes the
  DB down from 1 GB.

The same memory pressure makes functional tests fail at login with an empty 403. Core's test
key includes the inode of `core/includes/bootstrap.inc`, and OrbStack renumbers a file's inode
when its cache is evicted. Hold the file open for the run (`exec 9< web/core/includes/bootstrap.inc`).
