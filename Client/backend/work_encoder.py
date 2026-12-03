import json
import tempfile
from Client.backend.assignment_decoder import decode_assignment
import zipremove as zipfile

def encode_work(assignment_path):
    assignment=decode_assignment(assignment_path)

    with open("data/app_data/dynamic/connection/token") as f:
        user_id=json.load(f)["UserID"]

    manifest={
        "assignment_id": assignment["assignment_id"],
        "student_id": user_id,
        "progress_level": assignment["progress_level"],
    }
    with zipfile.ZipFile(f"data/app_data/dynamic/sync_cache/work/{assignment["assignment_id"]}.work","w") as work_package:
        with zipfile.ZipFile(assignment_path,"r") as assignment_file:
            with tempfile.TemporaryDirectory() as temp_dir:
                for work in assignment["student_work"]:
                    work_file=assignment_file.extract(f"student_work/{work}", path=temp_dir)
                    work_package.write(filename=work_file, arcname=f"work/{work}")
        work_package.writestr("manifest.json",json.dumps(manifest))
