package com.travelx.dao;


import com.travelx.model.Booking;

import java.sql.*;
import java.util.ArrayList;
import java.util.List;

public class BookingDAO {

    public int create(Booking b) throws SQLException {
        String sql = "INSERT INTO bookings (property_id, guest_id, check_in, check_out, guests, total_price, status, payment_status) " +
                     "VALUES (?, ?, ?, ?, ?, ?, 'CONFIRMED', 'PAID')";
        try (Connection con = DBConnection.getConnection();
             PreparedStatement ps = con.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {
            ps.setInt(1, b.getPropertyId());
            ps.setInt(2, b.getGuestId());
            ps.setDate(3, b.getCheckIn());
            ps.setDate(4, b.getCheckOut());
            ps.setInt(5, b.getGuests());
            ps.setBigDecimal(6, b.getTotalPrice());
            int rows = ps.executeUpdate();
            if (rows > 0) {
                ResultSet keys = ps.getGeneratedKeys();
                if (keys.next()) return keys.getInt(1);
            }
        }
        return -1;
    }

    public List<Booking> findByGuest(int guestId) throws SQLException {
        String sql = "SELECT b.*, p.title AS p_title, p.city AS p_city, p.image_url AS p_image " +
                     "FROM bookings b JOIN properties p ON b.property_id = p.id " +
                     "WHERE b.guest_id = ? ORDER BY b.created_at DESC";
        List<Booking> list = new ArrayList<>();
        try (Connection con = DBConnection.getConnection();
             PreparedStatement ps = con.prepareStatement(sql)) {
            ps.setInt(1, guestId);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) {
                    Booking b = new Booking();
                    b.setId(rs.getInt("id"));
                    b.setPropertyId(rs.getInt("property_id"));
                    b.setGuestId(rs.getInt("guest_id"));
                    b.setCheckIn(rs.getDate("check_in"));
                    b.setCheckOut(rs.getDate("check_out"));
                    b.setGuests(rs.getInt("guests"));
                    b.setTotalPrice(rs.getBigDecimal("total_price"));
                    b.setStatus(rs.getString("status"));
                    b.setPaymentStatus(rs.getString("payment_status"));
                    b.setPropertyTitle(rs.getString("p_title"));
                    b.setPropertyCity(rs.getString("p_city"));
                    b.setPropertyImage(rs.getString("p_image"));
                    list.add(b);
                }
            }
        }
        return list;
    }

    public boolean cancel(int bookingId, int guestId) throws SQLException {
        String sql = "UPDATE bookings SET status = 'CANCELLED' WHERE id = ? AND guest_id = ?";
        try (Connection con = DBConnection.getConnection();
             PreparedStatement ps = con.prepareStatement(sql)) {
            ps.setInt(1, bookingId);
            ps.setInt(2, guestId);
            return ps.executeUpdate() > 0;
        }
    }
}