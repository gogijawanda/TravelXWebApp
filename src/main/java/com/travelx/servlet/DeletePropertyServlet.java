package com.travelx.servlet;

import com.travelx.dao.PropertyDAO;
import com.travelx.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.sql.SQLException;

@WebServlet("/DeletePropertyServlet")
public class DeletePropertyServlet extends HttpServlet {

    /**
	 * 
	 */
	private static final long serialVersionUID = 741348833491773764L;

	@Override
    protected void doGet(HttpServletRequest req, HttpServletResponse resp)
            throws ServletException, IOException {
        User user = (User) req.getSession().getAttribute("user");
        try {
            int id = Integer.parseInt(req.getParameter("id"));
            new PropertyDAO().delete(id, user.getId());
            resp.sendRedirect("MyPropertiesServlet?msg=Property+deleted");
        } catch (SQLException | NumberFormatException e) {
            throw new ServletException(e);
        }
    }
}