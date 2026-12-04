import os
import tempfile
import json
import zipremove as zipfile
from Client.backend.assignment_decoder import get_manifest

def decode_review(review_path):
    review=[]
    with tempfile.TemporaryDirectory() as temp_dir:
        with zipfile.ZipFile(review_path) as review_file:
            review_file.extractall(temp_dir)
        for work_file in os.listdir(temp_dir):
            review.append(decode_work(f"{temp_dir}/{work_file}"))
    return review

def decode_work(work_path):
    with zipfile.ZipFile(work_path,"r") as work_file:
        manifest= json.loads(work_file.open("manifest.json").read())
        manifest["work"]=work_file.namelist()
    return manifest