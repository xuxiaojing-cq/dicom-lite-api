"""生成一个合法的测试用 DICOM 文件（不含真实患者数据）。

用法：
    python scripts/make_sample_dicom.py                 # 生成一个患者、一个检查、两个序列、三个实例
    python scripts/make_sample_dicom.py --out /tmp/x    # 指定输出目录

生成的文件用于开发与测试，可放心提交、分享。
"""

import argparse
from pathlib import Path

from pydicom.dataset import Dataset, FileMetaDataset
from pydicom.uid import ExplicitVRLittleEndian, generate_uid

DOC_ROOT = generate_uid(prefix="1.2.826.0.1.3680043.8.498.")


def _file_meta(sop_class_uid: str, sop_instance_uid: str) -> FileMetaDataset:
    meta = FileMetaDataset()
    meta.FileMetaInformationVersion = b"\x00\x01"
    meta.MediaStorageSOPClassUID = sop_class_uid
    meta.MediaStorageSOPInstanceUID = sop_instance_uid
    meta.TransferSyntaxUID = ExplicitVRLittleEndian
    return meta


def build_study(out_dir: Path, patient_id: str = "TEST0001", modality: str = "CT") -> list[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    patient_name = "TEST^PATIENT"
    study_uid = generate_uid(prefix="1.2.826.0.1.3680043.8.498.")
    sop_class_uid = "1.2.840.10008.5.1.4.1.1.2"  # CT Image Storage

    written: list[Path] = []
    # 两个序列，总共三个实例
    plan = [("SERIES_A", 1, 2), ("SERIES_B", 2, 1)]
    for series_label, series_number, count in plan:
        series_uid = generate_uid(prefix="1.2.826.0.1.3680043.8.498.")
        for i in range(1, count + 1):
            sop_uid = generate_uid(prefix="1.2.826.0.1.3680043.8.498.")

            ds = Dataset()
            ds.file_meta = _file_meta(sop_class_uid, sop_uid)

            # 患者层
            ds.PatientName = patient_name
            ds.PatientID = patient_id
            ds.PatientBirthDate = "19800101"
            ds.PatientSex = "O"

            # 检查层
            ds.StudyInstanceUID = study_uid
            ds.StudyDate = "20261126"
            ds.StudyTime = "090000"
            ds.StudyDescription = "TEST STUDY"
            ds.AccessionNumber = "ACC0001"

            # 序列层
            ds.SeriesInstanceUID = series_uid
            ds.SeriesNumber = series_number
            ds.SeriesDescription = series_label
            ds.Modality = modality

            # 实例层
            ds.SOPClassUID = sop_class_uid
            ds.SOPInstanceUID = sop_uid
            ds.InstanceNumber = i

            # 一张 1x1 的极小像素数据，够让文件合法即可
            ds.Rows = 1
            ds.Columns = 1
            ds.BitsAllocated = 16
            ds.BitsStored = 12
            ds.HighBit = 11
            ds.PixelRepresentation = 0
            ds.SamplesPerPixel = 1
            ds.PhotometricInterpretation = "MONOCHROME2"
            ds.PixelData = b"\x00\x00"

            path = out_dir / f"{series_label}_instance{i}.dcm"
            ds.save_as(path, write_like_original=False)  # 写出带 preamble + file meta 的标准 DICOM
            written.append(path)

    return written


def main() -> None:
    parser = argparse.ArgumentParser(description="生成测试用 DICOM 文件")
    parser.add_argument("--out", default="samples", help="输出目录（默认 ./samples）")
    args = parser.parse_args()

    files = build_study(Path(args.out))
    print(f"study_uid 已内置，共生成 {len(files)} 个文件：")
    for f in files:
        print(f"  {f}  ({f.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
