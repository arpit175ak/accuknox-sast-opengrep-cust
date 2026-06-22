import java.sql.Connection;
import java.sql.Statement;
import java.sql.ResultSet;
import javax.servlet.http.HttpServletRequest;

public class UserController {

    public ResultSet getCustomer(HttpServletRequest request, Connection connection) throws Exception {
        String customerId = request.getParameter("id");

        Statement statement = connection.createStatement();
        String query = "SELECT * FROM customers WHERE id = " + customerId;

        return statement.executeQuery(query);
    }

    public String redirectCustomer(HttpServletRequest request) {
        String redirectUrl = request.getParameter("url");
        return "redirect:" + redirectUrl;
    }

    public boolean isAdmin(HttpServletRequest request) {
        String role = request.getParameter("role");

        if (role.equals("admin")) {
            return true;
        }

        return false;
    }
}
