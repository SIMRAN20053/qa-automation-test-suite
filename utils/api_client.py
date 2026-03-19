import requests 
BASE_URL="https://qa-testing-navy.vercel.app"

class APIClient:
    def __init__(self, candidate_id):
        self.headers={
        "X-Candidate-ID":candidate_id
        }
        self.token=None
    def authenticate(self):
        res=requests.post(f"{BASE_URL}/api/auth",headers=self.headers)
        self.token=res.json().get("token")
        self.headers["Authorization"] = f"Bearer {self.token}"
        return res
    def create_video(self):
        return requests.post(f"{BASE_URL}/api/videos/", headers=self.headers)
    def get_videos(self, video_id):
        return requests.get(f"{BASE_URL}/api/videos/{video_id}", headers=self.headers)
    def process_captions(self, video_id):
        return requests.post(f"{BASE_URL}/api/videos/{video_id}/process-captions", headers=self.headers)
    def get_captions(self,video_id):
        return requests.get(f"{BASE_URL}/api/captions?videoId={video_id}", headers=self.headers)
    def delete_video(self,video_id):
        return requests.delete(f"{BASE_URL}/api/videos/{video_id}",headers=self.headers)
    