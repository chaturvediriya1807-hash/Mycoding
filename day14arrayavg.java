public class day14arrayavg
{
    public  static void main(String[] args)
    {
        int[] arr={12, 45, 7, 89, 34, 21};
        int sum = 0;
        
        for (int i=0;i<arr.length;i++)
        {
            sum=sum+arr[i];
           
        }
        double avg = (double) sum / arr.length;
        System.out.println(avg);
    }
}