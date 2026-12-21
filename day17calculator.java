public class day17calculator
{
    public static void add(int a,int b)
    {
        System.out.println("Sum is: "+(a+b));
    }
    public static void add(int a,int b,int c)
    {
        System.out.println("Sum is: "+(a+b+c));
    }
    public static void add(double a,double b)
    {
        System.out.println("Sum is: "+(a+b));
    }
    public static void main(String[] args)
    {
        add(5,6);
        add(4,5,6);
        add(5.6,6.7);
    }
}