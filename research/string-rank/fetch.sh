#!/usr/bin/env bash
set -eu
mkdir -p raw
fetch() {
    curl --fail --retry 3 -L "$1" -o "raw/$2"
}
fetch https://arxiv.org/src/1304.7918 boo.tar
fetch https://arxiv.org/src/1307.3534 aux.tar
if [ "$#" -gt 0 ] && [ "$1" = "cms" ]; then
    base=https://opendata.cern.ch/record
    fetch "$base/14220/files/Cert_271036-284044_13TeV_Legacy2016_Collisions16_JSON.txt" cert.json
    fetch "$base/30525/files/CMS_Run2016G_JetHT_NANOAOD_UL2016_MiniAODv2_NanoAODv9-v1_130000_file_index.json_0" G.root
    fetch "$base/30525/files/CMS_Run2016G_JetHT_NANOAOD_UL2016_MiniAODv2_NanoAODv9-v1_260000_file_index.json_8" G260000.root
    fetch "$base/30558/files/CMS_Run2016H_JetHT_NANOAOD_UL2016_MiniAODv2_NanoAODv9-v1_70000_file_index.json_2" H70000.root
fi
