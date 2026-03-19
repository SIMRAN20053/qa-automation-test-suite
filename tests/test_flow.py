import time 
def wait_for_complete(client, video_id):
    for i in range(10):
        res=client.get_videos(video_id)
        status=res.json().get("status") 
        if status=="completed":
            return True
        time.sleep(2)
        return False
def test_full(client):
        create=client.create_video()
        assert create.status_code==201
        video_id=create.json()["id"]
        client.process_captions(video_id)
        assert wait_for_complete(client,video_id)
        captions=client.get_captions(video_id)
        assert captions.status_code==200
        delete=client.delete_video(video_id)
        assert delete.status_code==200