from abc import ABC,abstractmethod
from statistics import median_high

class  Media(ABC):
    def __init__(self,title,duration = None):
        self.title = title
        self.duration = duration

    @abstractmethod
    def play(self):
        pass

    @abstractmethod
    def stop(self):
        pass

    def __str__(self):
        return self.title

class AudioFile(Media):
     def play(self):
         print('playing audio : ',{self.title},' Time : ',self.duration)

     def stop(self):
         print('stopping audio : ',{self.title},' Time : ',self.duration)


class VideoFile(Media):
     def play(self):
         print('playing video : ',{self.title},' Time : ',self.duration)

     def stop(self):
         print('stopping video : ',{self.title},' Time : ',self.duration)


class StreamingMedia(Media):
     def play(self):
         print('Streaming : ',{self.title})

     def stop(self):
         print('Stop Streaming : ',{self.title})

class Podcast(Media):
 

    def play(self):
        print('Playing podcast episode: ',self.title)

    def stop(self):
                print('Stopping podcast : ',self.title)



class Playlist:

    def __init__(self,name):
        self.name = name
        self.items=[]

    def add_media(self,media_obj):

        self.items.append(media_obj)

    def remove_media(self,media_obj):
        if media_obj in self.items:
            self.items.remove(media_obj)
            print(media_obj,' deleted')
        else:
            print(media_obj,' not found')
    
    def play_all(self):
        print('Playing Playlist: ',self.name)
        for media in self.items:
            media.play()
            media.stop()
        print(" Playlist finished.")
        
    
a1 = AudioFile('Song - blue.mp3',210)
v1 = VideoFile('video - Spiderman.mp4',120)
s1 = StreamingMedia('Live Stream - Cricket')
pod = Podcast('Putin Meet Modi')
playlist = Playlist("smit's Favourite")
name = input('add audio/video')
if '.mp3' in name:
    playlist.add_media(AudioFile(name))
playlist.add_media(a1)
playlist.add_media(v1)
playlist.remove_media(v1)
playlist.add_media(s1)
playlist.add_media(pod)
playlist.play_all()