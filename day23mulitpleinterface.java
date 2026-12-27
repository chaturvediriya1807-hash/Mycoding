interface Camera {
    void clickPhoto();
}

interface MusicPlayer {
    void playMusic();
}

class Smartphone implements Camera, MusicPlayer {

    public void clickPhoto() {
        System.out.println("Photo clicked");
    }

    public void playMusic() {
        System.out.println("Music playing");
    }
}
public class day23mulitpleinterface
{
    public static void main(String[] args)
    {
        Camera c = new Smartphone();
        MusicPlayer m = new Smartphone();
        c.clickPhoto();
        m.playMusic();
    }
}