package com.example.pos.model;

import jakarta.persistence.*;
import java.time.OffsetDateTime;

@Entity
@Table(name = "payments")
public class Payment {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private Long orderId;
    private Integer amountCents;
    private String method;
    private OffsetDateTime createdAt = OffsetDateTime.now();

    public Payment() {}
    public Payment(Long orderId, Integer amountCents, String method) {
        this.orderId = orderId;
        this.amountCents = amountCents;
        this.method = method;
    }

    public Long getId() { return id; }
}
