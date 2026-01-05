#!/bin/bash

set -eux -o pipefail

pycodestyle --ignore=E501,W504,E121,E265 -- *.py
bashate -- *.sh
shellcheck -- *.sh

echo Success

