public class day17student
{
    public static int calculateMarks(int maths , int science)
    {
        return maths+science;
    }
    public static int calculateMarks(int maths,int science,int english)
    {
        return maths+science+english;
    }
    public static void main(String[] args)
    {
        int result = calculateMarks(80,90);
        System.out.println(result);

       int response = calculateMarks(80,90,85);
       System.out.println(response);
}
}