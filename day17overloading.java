public class day17overloading 
{
    public static void multiply(int a , int b)
    {
        System.out.println("product is: "+ (a*b));
    }
    public static void multiply(int a,int b,int c)
    {
        System.out.println("product is: "+(a*b*c));
    }
    public static void main(String[] args)
    {
       multiply(5,6);
        multiply(6,7,8);
        
    }
}