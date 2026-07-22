from moviepy import VideoFileClip, TextClip, CompositeVideoClip

clip = VideoFileClip("demo4.mp4").subclipped(0, 19)

txt_clip = (
    TextClip(
        text="zohaib105",
        font_size=40,
        color="Black",
        
    )
    .with_position("center",40)
    .with_duration(19)
)

video = CompositeVideoClip([clip, txt_clip])

video.write_videofile("test1.mp4")