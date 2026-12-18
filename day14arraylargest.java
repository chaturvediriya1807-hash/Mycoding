public class day14arraylargest
{
    public static void main(String[] args)
    {
        int[]  arr = {12, 45, 7, 89, 34, 21};
        int largest = arr[0];

        for(int i=0;i<arr.length;i++)
        {
            if(arr[i]>largest)
            {
                largest=arr[i];
            }
        }
        System.out.println(largest);
    }
}