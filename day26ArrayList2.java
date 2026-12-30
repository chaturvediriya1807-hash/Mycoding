import java.util.ArrayList ;
 
public class day26ArrayList2
{
    public static void main(String [] args)
    {
        ArrayList<Integer> numbers=new ArrayList<>();

        numbers.add(10);
        numbers.add(20);
        numbers.add(30);
        numbers.add(40);
        numbers.add(50);

        
        for (int i = 0; i < numbers.size(); i++)
{
    System.out.println(numbers.get(i));
}
       numbers.set(2, 100);

       
        numbers.remove(0);

       
        System.out.println("Final List: " + numbers);
    }
}