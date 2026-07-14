package com.travelx.servlet;

import com.travelx.dao.PropertyDAO;
import com.travelx.model.Property;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.sql.SQLException;

@WebServlet("/ListingDetailsServlet")
public class ListingDetailsServlet extends HttpServlet {

    @Override
    protected void doGet(HttpServletRequest req, HttpServletResponse resp)
            throws ServletException, IOException {
        try {
            int id = Integer.parseInt(req.getParameter("id"));
            Property p = new PropertyDAO().findById(id);
            if (p == null) {
                resp.sendRedirect(req.getContextPath() + "/ListingsServlet");
                return;
            }
            req.setAttribute("property", p);
            req.getRequestDispatcher("listing-details.jsp").forward(req, resp);
        } catch (SQLException | NumberFormatException e) {
            throw new ServletException(e);
        }
    }
}
