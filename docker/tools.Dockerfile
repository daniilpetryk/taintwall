# syntax=docker/dockerfile:1
# Copyright 2026 Daniil Petryk
# SPDX-License-Identifier: Apache-2.0
#
# Never built. Pins the tool images the Makefile and pre-commit hooks run, in a
# format Dependabot understands, so they get tag and digest updates like the
# real images. Read with: sed -n 's/^FROM \(.*\) AS <name>$/\1/p'

FROM hadolint/hadolint:v2.16.1@sha256:e34c5043282e5d76212d5aff8e0cf002fb9348d6ccf19bd487b4a4675a16ff6d AS hadolint
FROM anchore/grype:v0.122.1@sha256:661583704a253c0448ed63998b5ea2cd9d5a76ee71eedc4aed439b8ce3e93a1c AS grype
