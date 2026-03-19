import requests 
from conftest import client
BASE_URL="https://qa-testing-navy.vercel.app"
def test_header():
    res=requests.post(f"{BASE_URL}/api/auth")
    assert res.status_code!=200
def test_invalid_video(client):
    res=client.get_videos(999999999999999)
    print("Invalid video response:", res.text)
    assert res.status_code!=200
def test_fetchbefore_processing(client):
    create=client.create_video()
    print("Create response:", create.text) 
    video_id=create.json()["id"]
    captions=client.get_captions(video_id)
    print("Captions response:", captions.text)
    assert captions.status_code!=200
    client.delete_video(video_id)
def test_doubletrigger(client):
    create = client.create_video()

    print("Create response:", create.text)

    assert create.status_code == 201

    data = create.json()
    print("Create response:", data)

    video_id = data.get("id")
    assert video_id is not None, "Video ID missing"

    client.process_captions(video_id)

    second = client.process_captions(video_id)

    print("Second trigger response:", second.text)

    assert second.status_code != 200

    client.delete_video(video_id)
def test_without_auth():
    res = requests.post("https://qa-testing-navy.vercel.app/api/videos/")
    assert res.status_code != 201
def test_invalid_token():
    import requests
    headers = {
        "Authorization": "Bearer invalidtoken"
    }
    res = requests.post(f"{BASE_URL}/api/videos/", headers=headers)
    assert res.status_code != 201
def test_delete_other_video(client):
    video_id = 1  # random ID
    res = client.delete_video(video_id)
    assert res.status_code != 200
def test_missing_video_id(client):
    res = client.get_videos("")
    assert res.status_code != 200
def test_large_input(client):
    res = client.get_videos("A"*1000)
    assert res.status_code != 200
def test_missing_bearer_prefix():
    import requests

    headers = {
        "Authorization": "invalidtoken"   # no Bearer
    }

    res = requests.post(
        "https://qa-testing-navy.vercel.app/api/videos/",
        headers=headers
    )

    print("Missing Bearer:", res.text)

    assert res.status_code != 201
def test_process_invalid_video(client):
    res = client.process_captions(9999999)

    print("Process invalid video:", res.text)

    assert res.status_code != 200
def test_delete_twice(client):
    create = client.create_video()
    video_id = create.json()["id"]

    client.delete_video(video_id)
    res = client.delete_video(video_id)

    print("Delete twice:", res.text)

    assert res.status_code != 200
def test_list_vs_single_video(client):
    res = client.get_videos("")   

    print("List vs single:", res.text)

    assert isinstance(res.json(), dict)  
def test_processing_status_consistency(client):
    create = client.create_video()
    video_id = create.json()["id"]
    client.process_captions(video_id)
    import time
    statuses = []
    for i in range(5):
        res = client.get_videos(video_id)
        status = res.json().get("status")
        print(f"Attempt {i}: {status}")
        statuses.append(status)
        time.sleep(2)
    assert "completed" in statuses
def test_parallel_processing(client):
    create = client.create_video()
    video_id = create.json()["id"]

    res1 = client.process_captions(video_id)
    res2 = client.process_captions(video_id)

    print("First:", res1.text)
    print("Second:", res2.text)

    assert res2.status_code != 200