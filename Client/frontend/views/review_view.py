from Client.frontend.widgets.frames import AttachmentsFrame, ScrollableContentFrame
from Client.backend.review_decoder import decode_review

class ReviewViewer(ScrollableContentFrame):
    def __init__(self, master,review_path,**kwargs):
        ScrollableContentFrame.__init__(self,master, title=review_path.split("/")[-1], **kwargs)
        self.master=master
        self.review_path = review_path
        self.review=decode_review(self.review_path)

        self.per_student_views=[]
        for student in self.review:
            self.per_student_views.append(
                AttachmentsFrame(
                    self,
                    title=student["student_id"],
                    paths=student["work"],
                    write_permission=False
                )
            )

        for frame in self.per_student_views:
            frame.pack(fill="x",expand=True, padx=5, pady=5)
