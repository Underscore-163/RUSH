import tempfile
from Client.frontend.widgets.frames import AttachmentsFrame, ScrollableContentFrame
from Client.backend.review_decoder import decode_review
import zipremove as zipfile
import Client.backend.utils as utils

class ReviewViewer(ScrollableContentFrame):
    def __init__(self, master,review_path,**kwargs):
        ScrollableContentFrame.__init__(self,master, title=review_path.split("/")[-1], **kwargs)
        self.master=master
        self.review_path = review_path
        self.review=decode_review(self.review_path)

        self.per_student_views=[]
        for student in self.review:
            internal_work_paths=[]
            for work in student["work"]:
                internal_work_paths.append(f"{student["student_id"]}/{work}")
            internal_work_paths.pop(internal_work_paths.index(student["student_id"]+"/manifest.json"))
            self.per_student_views.append(
                AttachmentsFrame(
                    self,
                    title=student["student_id"],
                    paths=internal_work_paths,
                    write_permission=False,
                    open_file_callback=self.open_compressed_student_work,
                )
            )

        for frame in self.per_student_views:
            frame.pack(fill="x",expand=True, padx=5, pady=5)

    def open_compressed_student_work(self,attachment_path):
        student_id=attachment_path.split("/")[0]
        work_name=attachment_path.split("/")[-1]
        file_extension= "." + work_name.split(".")[-1]
        print(work_name)
        with tempfile.TemporaryDirectory() as temp_dir:
            with zipfile.ZipFile(self.review_path, "r") as review_file:
                student_file_path=review_file.extract(f"{student_id}.work",temp_dir)
            with zipfile.ZipFile(student_file_path, "r") as student_file:
                with tempfile.NamedTemporaryFile(delete=False,suffix=file_extension) as temp_file:
                    temp_file.write(student_file.read("work/"+work_name))
        utils.open_file(temp_file.name)

