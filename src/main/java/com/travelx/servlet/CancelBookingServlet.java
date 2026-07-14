package com.travelx.servlet;

import com.travelx.dao.BookingDAO;
import com.travelx.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.sql.SQLException;

@WebServlet("/CancelBookingServlet")
public class CancelBookingServlet extends HttpServlet {

    @Override
    protected void doGet(HttpServletRequest req, HttpServletResponse resp)
            throws ServletException, IOException {
        User user = (User) req.getSession().getAttribute("user");
        try {
            int id = Integer.parseInt(req.getParameter("id"));
            new BookingDAO().cancel(id, user.getId());
            resp.sendRedirect("MyBookingsServlet?msg=Booking+cancelled");
        } catch (SQLException | NumberFormatException e) {
            throw new ServletException(e);
        }
    }
}