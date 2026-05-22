import requests
from config import BASE_URL, CANDIDATE_ID


class APIClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "X-Candidate-ID": CANDIDATE_ID,
            "Content-Type": "application/json"
        })

    def auth(self):
        # Try auth but DON'T fail if it behaves differently
        res = self.session.post(f"{BASE_URL}/api/auth")

        if res.status_code in [200, 201]:
            try:
                data = res.json()
                token = data.get("token")

                if token:
                    self.session.headers.update({
                        "Authorization": f"Bearer {token}"
                    })
            except:
                pass  # ignore if response not JSON

    def create_video(self):
        res = self.session.post(f"{BASE_URL}/api/videos")
        assert res.status_code in [200, 201]
        return res.json()

    def get_video(self, vid):
        return self.session.get(f"{BASE_URL}/api/videos/{vid}")

    def process(self, vid):
        return self.session.post(f"{BASE_URL}/api/videos/{vid}/process-captions")

    def captions(self, vid):
        return self.session.get(f"{BASE_URL}/api/captions?videoId={vid}")

    def delete(self, vid):
        return self.session.delete(f"{BASE_URL}/api/videos/{vid}")