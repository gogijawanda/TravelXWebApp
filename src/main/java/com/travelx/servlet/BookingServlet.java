package com.travelx.servlet;

import com.travelx.dao.BookingDAO;
import com.travelx.dao.PropertyDAO;
import com.travelx.model.Booking;
import com.travelx.model.Property;
import com.travelx.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.math.BigDecimal;
import java.sql.Date;
import java.sql.SQLException;
import java.time.LocalDate;
import java.time.temporal.ChronoUnit;

@WebServlet("/BookingServlet")
public class BookingServlet extends HttpServlet {

    /** Show booking form for a given property id */
    @Override
    protected void doGet(HttpServletRequest req, HttpServletResponse resp)
            throws ServletException, IOException {
        try {
            int propertyId = Integer.parseInt(req.getParameter("propertyId"));
            Property p = new PropertyDAO().findById(propertyId);
            if (p == null) {
                resp.sendRedirect(req.getContextPath() + "/ListingsServlet");
                return;
            }
            req.setAttribute("property", p);
            req.getRequestDispatcher("booking.jsp").forward(req, resp);
        } catch (SQLException | NumberFormatException e) {
            throw new ServletException(e);
        }
    }

    /** Confirm booking (mock payment) */
    @Override
    protected void doPost(HttpServletRequest req, HttpServletResponse resp)
            throws ServletException, IOException {
        User user = (User) req.getSession().getAttribute("user");
        try {
            int propertyId = Integer.parseInt(req.getParameter("propertyId"));
            LocalDate ci = LocalDate.parse(req.getParameter("checkIn"));
            LocalDate co = LocalDate.parse(req.getParameter("checkOut"));
            int guests = Integer.parseInt(req.getParameter("guests"));

            Property p = new PropertyDAO().findById(propertyId);
            if (p == null) { resp.sendRedirect(req.getContextPath() + "/ListingsServlet"); return; }

            long nights = ChronoUnit.DAYS.between(ci, co);
            if (nights <= 0) {
                req.setAttribute("property", p);
                req.setAttribute("error", "Check-out must be after check-in.");
                req.getRequestDispatcher("booking.jsp").forward(req, resp);
                return;
            }
            if (guests < 1) {
                req.setAttribute("property", p);
                req.setAttribute("error", "At least one guest is required.");
                req.getRequestDispatcher("booking.jsp").forward(req, resp);
                return;
            }
            if (guests > p.getMaxGuests()) {
                req.setAttribute("property", p);
                req.setAttribute("error", "This property allows max " + p.getMaxGuests() + " guests.");
                req.getRequestDispatcher("booking.jsp").forward(req, resp);
                return;
            }

            BigDecimal total = p.getPricePerNight().multiply(BigDecimal.valueOf(nights));

            Booking b = new Booking();
            b.setPropertyId(propertyId);
            b.setGuestId(user.getId());
            b.setCheckIn(Date.valueOf(ci));
            b.setCheckOut(Date.valueOf(co));
            b.setGuests(guests);
            b.setTotalPrice(total);

            int id = new BookingDAO().create(b);
            if (id > 0) {
                resp.sendRedirect("MyBookingsServlet?msg=Booking+confirmed+successfully");
            } else {
                req.setAttribute("property", p);
                req.setAttribute("error", "Booking failed. Please try again.");
                req.getRequestDispatcher("booking.jsp").forward(req, resp);
            }
        } catch (SQLException | NumberFormatException e) {
            throw new ServletException(e);
        }
    }
}
