public class day25Multiplecatch
{
    public static void main(String[] args)
    {
      try {
          int a = 10;
          int b = 0;

          int result = a/b;
          System.out.println(result);
      }
      catch (ArithmeticException e)
      {
        System.out.println("Cannot Divided by Zero");
      }
      catch (Exception e)
      {
        System.out.println("General Error");
      }

    }
}