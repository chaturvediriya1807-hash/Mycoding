public class day16returnmethodeven
{
    static String checkEvenOdd(int n)
    {
      if(n%2==0)
      {
        return "Even";
      }
      else
      {
        return "Odd";
      }
    }
    public static void main(String[] args)
    {
        String result = checkEvenOdd(5);
         System.out.println("Number is: "+result);

    }
}