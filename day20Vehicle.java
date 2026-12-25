class vehicle {
     void start() {
          System.out.println("Vehicle is starting");
     }
}

class car extends vehicle {
    void drive(){
         System.out.println("Car is driving");
    }
}

public class day20Vehicle {
    public static void main(String[] args)
    {
        car c1 = new car();

        c1.start();
        c1.drive();
    }
}
