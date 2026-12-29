public class day25 {
    public static void main(String[] args) {

        try {
            int a = 10;
            int b = 0;

            int result = a / b;

            int[] numbers = {10, 20, 30};
            System.out.println(numbers[5]);
        }

        catch (ArithmeticException e) {
            System.out.println("Cannot divide by zero");
        }

        catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("Invalid array index");
        }

        catch (Exception e) {
            System.out.println("Something went wrong");
        }
    }
}