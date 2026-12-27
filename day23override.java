abstract class Shape
{
    abstract void area();

}

class Circle extends Shape{
    int radius = 5;
    @Override
    void area(){
        double result = 3.14 * radius * radius;
        System.out.println("Area is: "+ result);
    }
}
public class day23override
{
    public static void main(String[] args)
    {
        Shape s = new Circle();
        s.area();
    }
}
    