#!/bin/bash
pgrep -x xray > /dev/null && echo "active" || echo "inactive"
