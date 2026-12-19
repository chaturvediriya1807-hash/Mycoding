import java.util.Scanner;

public class day15array {
    public static void main(String[] args)
    {
        int[] numbers = {10, 20, 30, 40, 50};
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter number to search: ");
        int number = sc.nextInt();

        boolean found = false;

for(int i = 0; i < numbers.length; i++)
{
    if(numbers[i] == number)
    {
        found = true;
        break;
    }
}

if(found)
{
    System.out.println("Element found");
}
else
{
    System.out.println("Element not found");
}
    }
}