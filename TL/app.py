from TikTokLive import TikTokLiveClient
from TikTokLive.events import (
    CommentEvent, 
    ConnectEvent, 
    GiftEvent,
    DisconnectEvent, 
    LikeEvent, 
    ShareEvent,
    # ViewerUpdateEvent  # This might not exist - we'll handle it
)

client: TikTokLiveClient = TikTokLiveClient(
    unique_id="cube.id", 
    **{
        "enable_extended_gift_info": True,
        "process_initial_data": True
    }
)

@client.on("connect")
async def on_connect(event: ConnectEvent):
    print(f"Connected to room ID: {client.room_id}")
    print(f"Streamer: {event.unique_id}")

@client.on("comment")
async def on_comment(event: CommentEvent):
    print(f"{event.user.nickname} [@{event.user.unique_id}]: {event.comment}")

@client.on("gift")
async def on_gift(event: GiftEvent):
    if event.gift.is_repeating:
        print(f"{event.user.unique_id} sent {event.gift.count}x {event.gift.name} (repeating)")
    else:
        print(f"{event.user.unique_id} sent {event.gift.name}")

@client.on("like")
async def on_like(event: LikeEvent):
    print(f"{event.user.unique_id} liked (total: {event.total_likes})")

@client.on("share")
async def on_share(event: ShareEvent):
    print(f"{event.user.unique_id} shared the stream")

# Viewer count updates are handled differently in newer versions
@client.on("viewer_count")
async def on_viewer_count_update(count: int):
    print(f"Viewer count: {count}")

@client.on("disconnect")
async def on_disconnect(_):
    print("Disconnected from room")

if __name__ == '__main__':
    try:
        client.run()
    except KeyboardInterrupt:
        print("Stopped by user")