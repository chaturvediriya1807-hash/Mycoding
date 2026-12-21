public class day17area
{
    public static void area(int side)
    {
        System.out.println("Area of square is: "+(side*side));
    }
    public static void area(int length , int breadth)
    {
        System.out.println("Area of rectangle is: "+(length*breadth));
    }
    public static void main(String[] args)
    {
        area(5);
        area(5,8);
    }
}