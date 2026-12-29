# syntax=docker/dockerfile:1
# Copyright 2026 Daniil Petryk
# SPDX-License-Identifier: Apache-2.0
#
# Never built. Pins the tool images the Makefile and pre-commit hooks run, in a
# format Dependabot understands, so they get tag and digest updates like the
# real images. Read with: sed -n 's/^FROM \(.*\) AS <name>$/\1/p'

FROM hadolint/hadolint:v2.17.0@sha256:fcfb13bca1f605f3eb57d6afe57feb3451d1d4cbdfee1d3bdeeb3e7275b0f569 AS hadolint
FROM anchore/grype:v0.124.0@sha256:4a04a5aa499cf7b31034a7a64adc098d642ab35b76535db878503dfacf8e9a77 AS grype
