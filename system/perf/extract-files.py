#!/usr/bin/env -S PYTHONPATH=../../:../../../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-FileCopyrightText: Paranoid Android
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import blob_fixups_user_type
from extract_utils.main import ExtractUtils

from extract_utils_qti.fixups_blob import blob_fixup_qti
from extract_utils_qti.module import ExtractUtilsQTIModule, QTIComponentType

blob_fixups: blob_fixups_user_type = {
    'system/framework/QXPerformance.jar': blob_fixup_qti()
        .zipalign(),
    'system_ext/etc/init/perfservice.rc': blob_fixup_qti()
        .regex_replace(r'\non property:ro\.vendor\.qti\.per_boot_created=1\n(    [^\n]*\n)*', ''),
}  # fmt: skip

module = ExtractUtilsQTIModule(
    'perf',
    QTIComponentType.SYSTEM,
    blob_fixups=blob_fixups,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
